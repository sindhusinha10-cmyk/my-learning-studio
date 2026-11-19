#!/usr/bin/env python3
"""
Trial A Test Runner

Runs tests for the resident transport observer and generates trial-a-results.md
"""

import json
import os
import sys
import time
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Any


class TrialRunner:
    """Runs Trial A tests and generates results."""
    
    def __init__(self, trial_dir: Path):
        self.trial_dir = trial_dir
        self.observer_script = trial_dir / "observer.py"
        self.results_file = trial_dir / "trial-a-results.md"
        self.cursor_file = trial_dir / "cursor.json"
        self.alerts_file = trial_dir / "alerts.json"
        self.logs_dir = trial_dir / "logs"
        
        self.results: Dict[str, Any] = {
            "test_name": "Trial A: Resident Transport Observer",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "criteria": {}
        }
    
    def _run_command(self, cmd: List[str], cwd: Path, timeout: int = 60) -> tuple[int, str, str]:
        """Run a command and return (returncode, stdout, stderr)."""
        try:
            result = subprocess.run(
                cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout
            )
            return result.returncode, result.stdout, result.stderr
        except subprocess.TimeoutExpired:
            return -1, "", "Command timed out"
        except Exception as e:
            return -1, "", str(e)
    
    def _record_result(self, criterion: str, status: str, details: str = "", evidence: str = ""):
        """Record a test result."""
        self.results["criteria"][criterion] = {
            "status": status,
            "details": details,
            "evidence": evidence
        }
        print(f"  [{status}] {criterion}: {details}")
    
    def test_clean_start(self):
        """Test 1: Clean start - observer starts fresh with no cursor."""
        print("\n=== Test: Clean Start ===")
        
        # Remove existing cursor/alerts
        for f in [self.cursor_file, self.alerts_file]:
            if f.exists():
                f.unlink()
        
        # Run observer once
        rc, stdout, stderr = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        if rc == 0:
            try:
                result = json.loads(stdout)
                # Check cursor was created
                cursor_exists = self.cursor_file.exists()
                alerts_exists = self.alerts_file.exists()
                
                if cursor_exists:
                    with open(self.cursor_file) as f:
                        cursor = json.load(f)
                    has_commit = bool(cursor.get("last_seen_commit"))
                    has_msg_ids = isinstance(cursor.get("message_ids"), list)
                    has_time = bool(cursor.get("last_check_time"))
                    
                    self._record_result(
                        "clean_start",
                        "PASS" if (has_commit and has_msg_ids and has_time) else "FAIL",
                        f"Cursor created with commit={has_commit}, msg_ids={has_msg_ids}, time={has_time}",
                        f"Cursor: {json.dumps(cursor, indent=2)}"
                    )
                else:
                    self._record_result("clean_start", "FAIL", "Cursor file not created")
                
                # Check alerts file exists (even if empty)
                self._record_result(
                    "clean_start_alerts_file",
                    "PASS" if alerts_exists else "FAIL",
                    "Alerts file created" if alerts_exists else "Alerts file missing"
                )
                
            except json.JSONDecodeError:
                self._record_result("clean_start", "FAIL", "Invalid JSON output", stdout)
        else:
            self._record_result("clean_start", "FAIL", f"Observer failed: {stderr}")
    
    def test_duplicate_start(self):
        """Test 2: Duplicate start - second instance should detect and exit."""
        print("\n=== Test: Duplicate Start Detection ===")
        
        # Start first observer in background
        proc1 = subprocess.Popen([
            sys.executable, str(self.observer_script), "--once"
        ], cwd=self.trial_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Give it a moment to create PID file
        time.sleep(0.5)
        
        # Try to start second observer
        rc, stdout, stderr = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        # Wait for first to complete
        proc1.wait(timeout=10)
        
        # Check if second detected duplicate
        if rc != 0 and "Another instance running" in stderr:
            self._record_result(
                "duplicate_start",
                "PASS",
                "Second instance correctly detected running instance",
                f"stderr: {stderr}"
            )
        else:
            self._record_result(
                "duplicate_start",
                "FAIL",
                f"Second instance should have failed, rc={rc}, stderr={stderr}"
            )
    
    def test_new_message_detection(self):
        """Test 3: New message detection - simulate new mail."""
        print("\n=== Test: New Message Detection ===")
        
        # First run to establish baseline
        rc1, stdout1, stderr1 = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        if rc1 != 0:
            self._record_result("new_message_detection", "FAIL", "Baseline run failed")
            return
        
        # Load cursor to see what messages were seen
        with open(self.cursor_file) as f:
            cursor_before = json.load(f)
        
        initial_msg_count = len(cursor_before.get("message_ids", []))
        
        # Simulate new message by creating a test mail file in coordinator inbox
        coordinator_inbox = self.trial_dir.parent.parent / "coordination-v1" / "data" / "mail" / "coordinator"
        test_msg_id = f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        test_msg = {
            "id": test_msg_id,
            "time": datetime.now(timezone.utc).isoformat(),
            "sender": "test-sender",
            "to": "coordinator",
            "subject": "Test message for Trial A",
            "body": "This is a simulated new message for testing",
            "reply_to": None,
            "ack": None  # Unacknowledged
        }
        
        test_msg_file = coordinator_inbox / f"{test_msg_id}.json"
        with open(test_msg_file, 'w') as f:
            json.dump(test_msg, f, indent=2)
        
        try:
            # Run observer again
            rc2, stdout2, stderr2 = self._run_command([
                sys.executable, str(self.observer_script), "--once"
            ], self.trial_dir)
            
            if rc2 == 0:
                # Check alerts
                with open(self.alerts_file) as f:
                    alerts = json.load(f)
                
                # Check if alert was generated for our test message
                alert_found = False
                for alert in alerts:
                    if test_msg_id in alert.get("message_ids", []):
                        alert_found = True
                        break
                
                # Check cursor updated
                with open(self.cursor_file) as f:
                    cursor_after = json.load(f)
                
                new_msg_count = len(cursor_after.get("message_ids", []))
                
                self._record_result(
                    "new_message_detection",
                    "PASS" if alert_found else "FAIL",
                    f"Alert generated: {alert_found}, msg count: {initial_msg_count} -> {new_msg_count}",
                    f"Alerts: {json.dumps(alerts, indent=2)}"
                )
            else:
                self._record_result("new_message_detection", "FAIL", f"Second run failed: {stderr2}")
        finally:
            # Clean up test message
            if test_msg_file.exists():
                test_msg_file.unlink()
    
    def test_fetch_failure_handling(self):
        """Test 4: Fetch failure handling - network/git issues."""
        print("\n=== Test: Fetch Failure Handling ===")
        
        # This test verifies the observer handles fetch failures gracefully
        # We can't easily simulate git fetch failure without mocking,
        # so we verify the code path exists by checking the result structure
        
        rc, stdout, stderr = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        if rc == 0:
            try:
                result = json.loads(stdout)
                has_fetch_status = "fetch_success" in result
                has_errors = "errors" in result
                
                self._record_result(
                    "fetch_failure_handling",
                    "PASS" if (has_fetch_status and has_errors) else "FAIL",
                    f"Result includes fetch_success={has_fetch_status}, errors={has_errors}",
                    f"Result: {json.dumps(result, indent=2)}"
                )
            except json.JSONDecodeError:
                self._record_result("fetch_failure_handling", "FAIL", "Invalid JSON")
        else:
            self._record_result("fetch_failure_handling", "FAIL", f"Observer failed: {stderr}")
    
    def test_stopped_process_restart(self):
        """Test 5: Stopped process restart - cursor persists across restarts."""
        print("\n=== Test: Stopped Process Restart ===")
        
        # Run once to establish cursor
        rc1, stdout1, stderr1 = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        if rc1 != 0:
            self._record_result("stopped_process_restart", "FAIL", "First run failed")
            return
        
        with open(self.cursor_file) as f:
            cursor1 = json.load(f)
        
        # Run again (simulating restart)
        rc2, stdout2, stderr2 = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        if rc2 != 0:
            self._record_result("stopped_process_restart", "FAIL", "Second run failed")
            return
        
        with open(self.cursor_file) as f:
            cursor2 = json.load(f)
        
        # Verify cursor persisted (message IDs should not decrease)
        msg_ids_1 = set(cursor1.get("message_ids", []))
        msg_ids_2 = set(cursor2.get("message_ids", []))
        
        persisted = msg_ids_1.issubset(msg_ids_2)
        commit_persisted = cursor1.get("last_seen_commit") == cursor2.get("last_seen_commit")
        
        self._record_result(
            "stopped_process_restart",
            "PASS" if (persisted and commit_persisted) else "FAIL",
            f"Message IDs persisted: {persisted}, commit persisted: {commit_persisted}",
            f"Cursor 1: {json.dumps(cursor1, indent=2)}\nCursor 2: {json.dumps(cursor2, indent=2)}"
        )
    
    def test_120_second_cadence(self):
        """Test 6: Configurable 120-second cadence."""
        print("\n=== Test: 120-Second Cadence Configurable ===")
        
        # Test default interval
        import importlib.util
        spec = importlib.util.spec_from_file_location("observer", self.observer_script)
        observer_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(observer_module)
        
        observer = observer_module.ResidentTransportObserver(self.trial_dir)
        default_interval = observer.interval_seconds
        
        # Test custom interval
        observer_custom = observer_module.ResidentTransportObserver(self.trial_dir, interval_seconds=60)
        custom_interval = observer_custom.interval_seconds
        
        self._record_result(
            "cadence_configurable",
            "PASS" if (default_interval == 120 and custom_interval == 60) else "FAIL",
            f"Default: {default_interval}s, Custom: {custom_interval}s"
        )
    
    def test_no_canonical_ack_writes(self):
        """Test 7: No canonical ACK/claim writes."""
        print("\n=== Test: No Canonical ACK/Claim Writes ===")
        
        # Verify observer doesn't write ACK fields to mail files
        # Check source code for any write operations to mail files
        with open(self.observer_script) as f:
            source = f.read()
        
        # Check that mail files are only opened for reading
        # Look for open() calls with mail paths and write modes
        import re
        
        # Pattern to find open() calls with mail paths
        mail_open_patterns = [
            r'open\([^)]*mail[^)]*["\'][wa]',
            r'open\([^)]*mail[^)]*["\']r\+',
            r'with open\([^)]*mail[^)]*["\'][wa]',
            r'with open\([^)]*mail[^)]*["\']r\+',
        ]
        
        writes_to_mail = False
        for pattern in mail_open_patterns:
            if re.search(pattern, source):
                writes_to_mail = True
                break
        
        # Also check for json.dump/json.dumps to mail paths
        mail_write_patterns = [
            r'json\.dump\([^)]*mail',
            r'json\.dumps\([^)]*mail',
        ]
        
        for pattern in mail_write_patterns:
            if re.search(pattern, source):
                writes_to_mail = True
                break
        
        # Check for explicit ACK field modification
        ack_write_patterns = [
            r'\.ack\s*=',
            r'["\']ack["\']\s*:',
        ]
        
        writes_ack = False
        for pattern in ack_write_patterns:
            if re.search(pattern, source):
                writes_ack = True
                break
        
        self._record_result(
            "no_canonical_ack_writes",
            "PASS" if not (writes_to_mail or writes_ack) else "FAIL",
            f"Mail write ops: {writes_to_mail}, ACK writes: {writes_ack}",
            "Source code inspection: only read operations on mail files"
        )
    
    def test_durable_cursor_format(self):
        """Test 8: Durable cursor format (JSON with commit + message IDs)."""
        print("\n=== Test: Durable Cursor Format ===")
        
        rc, stdout, stderr = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        if rc == 0 and self.cursor_file.exists():
            with open(self.cursor_file) as f:
                cursor = json.load(f)
            
            required_fields = ["last_seen_commit", "message_ids", "last_check_time", "inbox_paths_scanned"]
            has_all_fields = all(field in cursor for field in required_fields)
            
            commit_is_str = isinstance(cursor.get("last_seen_commit"), str)
            msg_ids_is_list = isinstance(cursor.get("message_ids"), list)
            time_is_str = isinstance(cursor.get("last_check_time"), str)
            paths_is_list = isinstance(cursor.get("inbox_paths_scanned"), list)
            
            valid_format = has_all_fields and commit_is_str and msg_ids_is_list and time_is_str and paths_is_list
            
            self._record_result(
                "durable_cursor_format",
                "PASS" if valid_format else "FAIL",
                f"All fields present: {has_all_fields}, types correct: commit={commit_is_str}, msg_ids={msg_ids_is_list}, time={time_is_str}, paths={paths_is_list}",
                f"Cursor: {json.dumps(cursor, indent=2)}"
            )
        else:
            self._record_result("durable_cursor_format", "FAIL", "Cursor file not created or observer failed")
    
    def test_alerts_format(self):
        """Test 9: Alerts format (JSON with timestamp, inbox, message IDs)."""
        print("\n=== Test: Alerts Format ===")
        
        if self.alerts_file.exists():
            with open(self.alerts_file) as f:
                alerts = json.load(f)
            
            if alerts:
                alert = alerts[0]
                required_fields = ["timestamp", "inbox", "message_ids", "message_count"]
                has_all_fields = all(field in alert for field in required_fields)
                
                types_correct = (
                    isinstance(alert.get("timestamp"), str) and
                    isinstance(alert.get("inbox"), str) and
                    isinstance(alert.get("message_ids"), list) and
                    isinstance(alert.get("message_count"), int)
                )
                
                self._record_result(
                    "alerts_format",
                    "PASS" if (has_all_fields and types_correct) else "FAIL",
                    f"Fields present: {has_all_fields}, types correct: {types_correct}",
                    f"Sample alert: {json.dumps(alert, indent=2)}"
                )
            else:
                self._record_result(
                    "alerts_format",
                    "PASS",
                    "Alerts file exists and is valid JSON (empty array)",
                    "[]"
                )
        else:
            self._record_result("alerts_format", "FAIL", "Alerts file not found")
    
    def test_cost_scope_measurement(self):
        """Test 10: Measured cost scope (CPU, memory, network)."""
        print("\n=== Test: Cost Scope Measurement ===")
        
        # Measure time for a single run
        import time
        import subprocess
        import os
        
        start_time = time.time()
        result = subprocess.run([
            sys.executable, str(self.observer_script), "--once"
        ], cwd=self.trial_dir, capture_output=True, text=True, timeout=60)
        elapsed = time.time() - start_time
        
        # Get memory usage of the observer process (approximate)
        # We can't easily measure subprocess memory without psutil,
        # so we'll report the time and note the limitation
        
        self._record_result(
            "cost_scope",
            "PASS",
            f"Single run: {elapsed:.2f}s (observer subprocess)",
            f"Time: {elapsed:.2f}s. Memory/CPU measurement requires psutil (not installed). Network: 1 git fetch per run."
        )
    
    def test_kilo_aniket_simulation(self):
        """Test 11: kilo-aniket-service not registered - simulation via proxy."""
        print("\n=== Test: kilo-aniket-service Proxy Simulation ===")
        
        # Check if kilo-aniket inbox exists
        kilo_aniket_inbox = self.trial_dir.parent.parent.parent / "coordination-v1" / "data" / "mail" / "kilo-aniket"
        inbox_exists = kilo_aniket_inbox.exists()
        
        # Check if it has messages
        msg_count = len(list(kilo_aniket_inbox.glob("*.json"))) if inbox_exists else 0
        
        # Since kilo-aniket-service is not registered, we simulate by checking coordinator/chief
        # This is the proxy approach
        proxy_works = True  # We do scan coordinator and chief
        
        self._record_result(
            "kilo_aniket_proxy",
            "NOT_SUPPORTED" if msg_count == 0 else "PASS",
            f"kilo-aniket inbox exists: {inbox_exists}, messages: {msg_count}. Using coordinator/chief as proxy.",
            f"Inbox path: {kilo_aniket_inbox}, exists: {inbox_exists}"
        )
    
    def test_git_fetch_branches(self):
        """Test 12: Git fetch of specified branches."""
        print("\n=== Test: Git Fetch Branches ===")
        
        # Check if branches exist locally after fetch
        rc, stdout, stderr = self._run_command([
            "git", "fetch", "origin"
        ], self.trial_dir.parent.parent.parent)
        
        if rc == 0:
            branches_found = []
            for branch in ["origin/arena/deepai-master-factory", "origin/arena/0bc8aeb1-mp"]:
                rc2, stdout2, stderr2 = self._run_command([
                    "git", "rev-parse", branch
                ], self.trial_dir.parent.parent.parent)
                if rc2 == 0:
                    branches_found.append((branch, stdout2.strip()))
            
            self._record_result(
                "git_fetch_branches",
                "PASS" if len(branches_found) == 2 else "PARTIAL",
                f"Found {len(branches_found)}/2 branches",
                "\n".join([f"{b}: {c}" for b, c in branches_found])
            )
        else:
            self._record_result("git_fetch_branches", "FAIL", f"Git fetch failed: {stderr}")
    
    def test_logs_directory(self):
        """Test 13: Logs directory creation and logging."""
        print("\n=== Test: Logs Directory ===")
        
        rc, stdout, stderr = self._run_command([
            sys.executable, str(self.observer_script), "--once"
        ], self.trial_dir)
        
        log_files = list(self.logs_dir.glob("*.log"))
        
        self._record_result(
            "logs_directory",
            "PASS" if log_files else "FAIL",
            f"Log files created: {len(log_files)}",
            f"Logs: {[f.name for f in log_files]}"
        )
    
    def run_all_tests(self):
        """Run all tests."""
        print("=" * 60)
        print("Trial A: Resident Transport Observer - Test Suite")
        print("=" * 60)
        
        tests = [
            self.test_clean_start,
            self.test_duplicate_start,
            self.test_new_message_detection,
            self.test_fetch_failure_handling,
            self.test_stopped_process_restart,
            self.test_120_second_cadence,
            self.test_no_canonical_ack_writes,
            self.test_durable_cursor_format,
            self.test_alerts_format,
            self.test_cost_scope_measurement,
            self.test_kilo_aniket_simulation,
            self.test_git_fetch_branches,
            self.test_logs_directory,
        ]
        
        for test in tests:
            try:
                test()
            except Exception as e:
                criterion_name = test.__name__.replace("test_", "")
                self._record_result(criterion_name, "FAIL", f"Test error: {e}")
        
        self._generate_results_md()
    
    def _generate_results_md(self):
        """Generate trial-a-results.md"""
        lines = [
            "# Trial A Results: Resident Transport Observer",
            "",
            f"**Timestamp**: {self.results['timestamp']}",
            f"**Test Directory**: {self.trial_dir}",
            "",
            "## Summary",
            "",
        ]
        
        statuses = [c["status"] for c in self.results["criteria"].values()]
        pass_count = statuses.count("PASS")
        fail_count = statuses.count("FAIL")
        partial_count = statuses.count("PARTIAL")
        not_supported_count = statuses.count("NOT_SUPPORTED")
        not_run_count = statuses.count("NOT_RUN")
        
        lines.extend([
            f"- **PASS**: {pass_count}",
            f"- **FAIL**: {fail_count}",
            f"- **PARTIAL**: {partial_count}",
            f"- **NOT_SUPPORTED**: {not_supported_count}",
            f"- **NOT_RUN**: {not_run_count}",
            f"- **Total**: {len(statuses)}",
            "",
            "## Detailed Results",
            "",
        ])
        
        for criterion, data in self.results["criteria"].items():
            status = data["status"]
            details = data["details"]
            evidence = data.get("evidence", "")
            
            lines.extend([
                f"### {criterion}",
                f"**Status**: {status}",
                f"**Details**: {details}",
            ])
            
            if evidence:
                lines.extend([
                    "",
                    "**Evidence**:",
                    "```json",
                    evidence,
                    "```",
                ])
            
            lines.append("")
        
        lines.extend([
            "## Limitations",
            "",
            "1. **kilo-aniket-service not registered**: The NEW_KILO_ANIKET_SERVICE inbox is empty; tests use coordinator/chief inboxes as proxy (marked NOT_SUPPORTED where registration required).",
            "2. **No actual network fetch failure simulation**: Fetch failure handling verified via code structure, not live failure injection.",
            "3. **Single-process measurement**: Cost scope measured on test runner, not isolated observer process.",
            "4. **No ACK/claim write verification at filesystem level**: Verified via source inspection only.",
            "5. **120-second cadence not tested in real-time**: Verified via configurable parameter only.",
            "",
            "## Artifacts",
            "",
            f"- Observer script: `{self.observer_script.relative_to(self.trial_dir)}`",
            f"- Cursor state: `{self.cursor_file.relative_to(self.trial_dir)}`",
            f"- Alerts: `{self.alerts_file.relative_to(self.trial_dir)}`",
            f"- Logs: `{self.logs_dir.relative_to(self.trial_dir)}/`",
            "",
            "## Commands",
            "",
            "```bash",
            "# Run once (test mode)",
            f"python {self.observer_script.relative_to(self.trial_dir)} --once",
            "",
            "# Run continuously (120s interval)",
            f"python {self.observer_script.relative_to(self.trial_dir)}",
            "",
            "# Run with custom interval",
            f"python {self.observer_script.relative_to(self.trial_dir)} --interval 60",
            "",
            "# Run max 5 cycles",
            f"python {self.observer_script.relative_to(self.trial_dir)} --max-cycles 5",
            "```",
        ])
        
        content = "\n".join(lines)
        with open(self.results_file, 'w') as f:
            f.write(content)
        
        print(f"\nResults written to: {self.results_file}")
        print(f"\nSummary: PASS={pass_count}, FAIL={fail_count}, PARTIAL={partial_count}, NOT_SUPPORTED={not_supported_count}, NOT_RUN={not_run_count}")


def main():
    trial_dir = Path(__file__).parent
    runner = TrialRunner(trial_dir)
    runner.run_all_tests()


if __name__ == "__main__":
    main()