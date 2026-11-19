#!/usr/bin/env python3
"""
Trial A: Resident Transport Observer

Fetches/reads existing mail service at 120-second cadence, maintains per-session
durable cursor/alerts with NO canonical ACK/claim writes.
"""

import json
import os
import sys
import time
import subprocess
import signal
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Set, Optional, Any
from dataclasses import dataclass, asdict
import threading
import atexit


@dataclass
class MailMessage:
    """Represents a mail message."""
    id: str
    time: str
    sender: str
    to: str
    subject: str
    body: str
    reply_to: Optional[str]
    ack: Optional[str]


@dataclass
class CursorState:
    """Durable cursor state."""
    last_seen_commit: str
    message_ids: List[str]
    last_check_time: str
    inbox_paths_scanned: List[str]


@dataclass
class Alert:
    """Alert for new unacknowledged messages."""
    timestamp: str
    inbox: str
    message_ids: List[str]
    message_count: int


class ResidentTransportObserver:
    """Resident transport observer for mail service."""
    
    def __init__(
        self,
        base_dir: Path,
        interval_seconds: int = 120,
        cursor_file: Optional[Path] = None,
        alerts_file: Optional[Path] = None,
        log_dir: Optional[Path] = None
    ):
        self.base_dir = base_dir
        self.interval_seconds = interval_seconds
        self.cursor_file = cursor_file or base_dir / "cursor.json"
        self.alerts_file = alerts_file or base_dir / "alerts.json"
        self.log_dir = log_dir or base_dir / "logs"
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        self.running = False
        self._lock = threading.Lock()
        self._pid_file = base_dir / "observer.pid"
        
        # Setup logging
        self._setup_logging()
        self.logger = logging.getLogger(__name__)
        
        # Mail inboxes to monitor (proxy for kilo-aniket-service)
        repo_root = base_dir.parent.parent.parent
        work_dir = repo_root / "work"
        self.inbox_paths = [
            work_dir / "coordination-v1" / "data" / "mail" / "coordinator",
            work_dir / "coordination-v1" / "data" / "mail" / "chief",
            work_dir / "coordination-v1" / "data" / "mail" / "kilo-aniket",
        ]
        
        # Remote branches to fetch
        self.remote_branches = [
            "origin/arena/deepai-master-factory",
            "origin/arena/0bc8aeb1-mp",
        ]
        
        # Load existing cursor state
        self.cursor = self._load_cursor()
        
    def _setup_logging(self):
        """Setup logging configuration."""
        log_file = self.log_dir / f"observer_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stderr)
            ]
        )
        
    def _load_cursor(self) -> CursorState:
        """Load cursor state from file."""
        if self.cursor_file.exists():
            try:
                with open(self.cursor_file, 'r') as f:
                    data = json.load(f)
                return CursorState(**data)
            except (json.JSONDecodeError, TypeError) as e:
                self.logger.warning(f"Failed to load cursor, starting fresh: {e}")
        
        # Default cursor state
        return CursorState(
            last_seen_commit="",
            message_ids=[],
            last_check_time=datetime.now(timezone.utc).isoformat(),
            inbox_paths_scanned=[]
        )
    
    def _save_cursor(self):
        """Save cursor state to file."""
        with self._lock:
            with open(self.cursor_file, 'w') as f:
                json.dump(asdict(self.cursor), f, indent=2)
    
    def _load_alerts(self) -> List[Alert]:
        """Load existing alerts."""
        if self.alerts_file.exists():
            try:
                with open(self.alerts_file, 'r') as f:
                    data = json.load(f)
                return [Alert(**a) for a in data]
            except (json.JSONDecodeError, TypeError):
                pass
        return []
    
    def _save_alerts(self, alerts: List[Alert]):
        """Save alerts to file."""
        with self._lock:
            with open(self.alerts_file, 'w') as f:
                json.dump([asdict(a) for a in alerts], f, indent=2)
    
    def _add_alert(self, alert: Alert):
        """Add a new alert."""
        alerts = self._load_alerts()
        alerts.append(alert)
        self._save_alerts(alerts)
        self.logger.warning(f"ALERT: {alert.message_count} new messages in {alert.inbox}")
    
    def _check_duplicate_start(self) -> bool:
        """Check if another instance is running."""
        if self._pid_file.exists():
            try:
                with open(self._pid_file, 'r') as f:
                    pid = int(f.read().strip())
                # Check if process exists
                try:
                    # On Windows, use OpenProcess to check existence
                    import ctypes
                    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
                    handle = ctypes.windll.kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
                    if handle:
                        ctypes.windll.kernel32.CloseHandle(handle)
                        self.logger.error(f"Another instance running with PID {pid}")
                        return True
                    else:
                        # Process doesn't exist, stale PID file
                        pass
                except (OSError, AttributeError):
                    # Fallback for non-Windows or if ctypes fails
                    try:
                        os.kill(pid, 0)
                        self.logger.error(f"Another instance running with PID {pid}")
                        return True
                    except OSError:
                        # Process doesn't exist, stale PID file
                        pass
            except (ValueError, OSError):
                pass
        return False
    
    def _write_pid(self):
        """Write PID file."""
        with open(self._pid_file, 'w') as f:
            f.write(str(os.getpid()))
    
    def _remove_pid(self):
        """Remove PID file."""
        if self._pid_file.exists():
            self._pid_file.unlink()
    
    def _run_git_fetch(self) -> tuple[bool, str]:
        """Fetch remote branches."""
        try:
            # Fetch all remotes
            result = subprocess.run(
                ["git", "fetch", "origin"],
                cwd=self.base_dir.parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=60
            )
            if result.returncode != 0:
                return False, f"git fetch failed: {result.stderr}"
            
            # Get latest commit for tracked branches
            commits = {}
            for branch in self.remote_branches:
                result = subprocess.run(
                    ["git", "rev-parse", branch],
                    cwd=self.base_dir.parent.parent.parent,
                    capture_output=True,
                    text=True,
                    timeout=30
                )
                if result.returncode == 0:
                    commits[branch] = result.stdout.strip()
                else:
                    commits[branch] = "UNKNOWN"
            
            commit_info = json.dumps(commits)
            return True, commit_info
            
        except subprocess.TimeoutExpired:
            return False, "git fetch timeout"
        except Exception as e:
            return False, f"git fetch error: {e}"
    
    def _scan_inbox(self, inbox_path: Path) -> List[MailMessage]:
        """Scan an inbox directory for mail messages."""
        messages = []
        if not inbox_path.exists():
            return messages
        
        for file_path in inbox_path.glob("*.json"):
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                msg = MailMessage(**data)
                messages.append(msg)
            except (json.JSONDecodeError, TypeError) as e:
                self.logger.warning(f"Failed to parse {file_path}: {e}")
        
        return messages
    
    def _detect_new_messages(self, inbox_path: Path, messages: List[MailMessage]) -> List[str]:
        """Detect new unacknowledged messages."""
        new_ids = []
        inbox_name = inbox_path.name
        
        for msg in messages:
            # Check if message is new (not in cursor)
            if msg.id not in self.cursor.message_ids:
                # Check if unacknowledged (ack is null)
                if msg.ack is None:
                    new_ids.append(msg.id)
        
        return new_ids
    
    def _update_cursor(self, commit_info: str, all_message_ids: List[str], inbox_paths: List[str]):
        """Update cursor state."""
        self.cursor.last_seen_commit = commit_info
        self.cursor.message_ids = list(set(self.cursor.message_ids + all_message_ids))
        self.cursor.last_check_time = datetime.now(timezone.utc).isoformat()
        self.cursor.inbox_paths_scanned = [str(p) for p in inbox_paths]
        self._save_cursor()
    
    def _perform_check(self) -> Dict[str, Any]:
        """Perform a single check cycle."""
        self.logger.info("Starting check cycle")
        results = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "fetch_success": False,
            "commit_info": "",
            "inboxes_scanned": 0,
            "total_messages": 0,
            "new_messages": 0,
            "alerts_generated": 0,
            "errors": []
        }
        
        # Step 1: Fetch remote branches
        fetch_success, commit_info = self._run_git_fetch()
        results["fetch_success"] = fetch_success
        results["commit_info"] = commit_info
        
        if not fetch_success:
            results["errors"].append(f"Fetch failed: {commit_info}")
            self.logger.error(f"Fetch failed: {commit_info}")
        
        # Step 2: Scan inboxes
        all_message_ids = []
        total_new = 0
        
        for inbox_path in self.inbox_paths:
            if not inbox_path.exists():
                self.logger.warning(f"Inbox not found: {inbox_path}")
                continue
            
            results["inboxes_scanned"] += 1
            messages = self._scan_inbox(inbox_path)
            results["total_messages"] += len(messages)
            
            # Collect all message IDs
            msg_ids = [m.id for m in messages]
            all_message_ids.extend(msg_ids)
            
            # Detect new unacknowledged messages
            new_ids = self._detect_new_messages(inbox_path, messages)
            
            if new_ids:
                total_new += len(new_ids)
                results["new_messages"] += len(new_ids)
                
                # Generate alert
                alert = Alert(
                    timestamp=datetime.now(timezone.utc).isoformat(),
                    inbox=inbox_path.name,
                    message_ids=new_ids,
                    message_count=len(new_ids)
                )
                self._add_alert(alert)
                results["alerts_generated"] += 1
                
                self.logger.info(f"New messages in {inbox_path.name}: {new_ids}")
        
        results["new_messages"] = total_new
        
        # Step 3: Update cursor
        self._update_cursor(commit_info, all_message_ids, self.inbox_paths)
        
        self.logger.info(f"Check cycle complete: {results}")
        return results
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals."""
        self.logger.info(f"Received signal {signum}, shutting down...")
        self.running = False
    
    def run(self, max_cycles: Optional[int] = None):
        """Run the observer loop."""
        if self._check_duplicate_start():
            return False
        
        self._write_pid()
        atexit.register(self._remove_pid)
        
        # Register signal handlers
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
        self.running = True
        self.logger.info(f"Starting observer with {self.interval_seconds}s interval")
        self.logger.info(f"Monitoring inboxes: {[str(p) for p in self.inbox_paths]}")
        self.logger.info(f"Tracking branches: {self.remote_branches}")
        
        cycle_count = 0
        while self.running:
            try:
                self._perform_check()
                cycle_count += 1
                
                if max_cycles and cycle_count >= max_cycles:
                    self.logger.info(f"Reached max cycles ({max_cycles}), stopping")
                    break
                
                # Sleep with periodic check for shutdown
                for _ in range(self.interval_seconds):
                    if not self.running:
                        break
                    time.sleep(1)
                    
            except Exception as e:
                self.logger.error(f"Error in check cycle: {e}", exc_info=True)
                time.sleep(5)  # Brief pause on error
        
        self.logger.info("Observer stopped")
        self._remove_pid()
        return True
    
    def run_once(self) -> Dict[str, Any]:
        """Run a single check cycle (for testing)."""
        if self._check_duplicate_start():
            return {"error": "Another instance running"}
        
        self._write_pid()
        try:
            result = self._perform_check()
            return result
        finally:
            self._remove_pid()


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Trial A: Resident Transport Observer")
    parser.add_argument("--interval", type=int, default=120, help="Check interval in seconds")
    parser.add_argument("--once", action="store_true", help="Run once and exit")
    parser.add_argument("--max-cycles", type=int, help="Maximum number of cycles")
    parser.add_argument("--base-dir", type=Path, help="Base directory")
    
    args = parser.parse_args()
    
    base_dir = args.base_dir or Path(__file__).parent
    
    observer = ResidentTransportObserver(
        base_dir=base_dir,
        interval_seconds=args.interval
    )
    
    if args.once:
        result = observer.run_once()
        print(json.dumps(result, indent=2))
        if "error" in result:
            sys.exit(1)
    else:
        observer.run(max_cycles=args.max_cycles)


if __name__ == "__main__":
    main()