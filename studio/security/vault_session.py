"""In-memory vault session with scrypt + HMAC keystream.

This module provides VaultSession for the Studio UI v2 routes:
- unlock/lock/status with per-process rate limiting (5 attempts / 60s)
- auto-lock after inactivity (default 30 min, configurable via LEARNING_STUDIO_VAULT_AUTOLOCK_SECONDS)
- never returns raw key values; status returns masked previews
- wrong password raises VaultError for HTTP 401 mapping
- rate limit exceeded raises VaultRateLimitedError for HTTP 429 mapping
"""

from __future__ import annotations

import os
import threading
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

# Reuse the crypto primitives from secret_vault.py
import sys
_STEP0 = Path(__file__).resolve().parents[2] / "paper new nov" / "step0"
if str(_STEP0) not in sys.path:
    sys.path.insert(0, str(_STEP0))

import secret_vault as vault_backend

# ---- Public exceptions ----------------------------------------------------------

class VaultError(Exception):
    """Raised for vault operational failures (wrong password, corrupt vault, etc.)."""


class VaultRateLimitedError(VaultError):
    """Raised when unlock attempts exceed the rate limit."""


class VaultUnavailable(RuntimeError):
    """Raised when the vault module cannot be initialized."""


# ---- Module-level state ---------------------------------------------------------

_session_lock = threading.Lock()
_session_instance: Optional["VaultSession"] = None
_set_secrets_cb: Optional[Callable[[Dict[str, str]], None]] = None
_clear_secrets_cb: Optional[Callable[[], None]] = None


# ---- Rate limiter (per-process, per vault path) ---------------------------------

class _RateLimiter:
    """In-memory rate limiter for failed unlock attempts per vault path."""

    _failures: Dict[str, List[float]] = {}
    _lock = threading.Lock()

    @classmethod
    def record_failure(cls, path: str) -> None:
        key = str(path)
        now = time.time()
        with cls._lock:
            if key not in cls._failures:
                cls._failures[key] = []
            cls._failures[key].append(now)
            cls._cleanup_locked(key, now)

    @classmethod
    def is_limited(cls, path: str) -> bool:
        key = str(path)
        now = time.time()
        with cls._lock:
            cls._cleanup_locked(key, now)
            return len(cls._failures.get(key, [])) >= 5

    @classmethod
    def clear(cls, path: str) -> None:
        key = str(path)
        with cls._lock:
            if key in cls._failures:
                del cls._failures[key]

    @classmethod
    def _cleanup_locked(cls, key: str, now: float) -> None:
        if key in cls._failures:
            cls._failures[key] = [t for t in cls._failures[key] if now - t < 60.0]

    @classmethod
    def get_retry_after(cls, path: str) -> int:
        """Seconds until the oldest failure in the window expires (for Retry-After header)."""
        key = str(path)
        now = time.time()
        with cls._lock:
            cls._cleanup_locked(key, now)
            failures = cls._failures.get(key, [])
            if not failures:
                return 0
            oldest = min(failures)
            return int(max(1, 60 - (now - oldest)))


# ---- VaultSession -----------------------------------------------------------------

class VaultSession:
    """Single-process vault session. Keys live only in memory; never written to disk."""

    def __init__(self, vault_path: Optional[Path] = None):
        self._vault_path = vault_path or vault_backend.VAULT_PATH
        self._store: Dict[str, str] = {}
        self._unlocked = False
        self._last_activity = 0.0
        self._activity_lock = threading.Lock()

    @property
    def _autolock_seconds(self) -> int:
        """Inactivity window; read per check so LEARNING_STUDIO_VAULT_AUTOLOCK_SECONDS is honored live."""
        try:
            return max(1, int(os.getenv("LEARNING_STUDIO_VAULT_AUTOLOCK_SECONDS", "1800")))
        except ValueError:
            return 1800

    @property
    def key_count(self) -> int:
        """Number of in-memory keys (names only; values never leave the session)."""
        return len(self._store)

    # ---- Public API --------------------------------------------------------------

    @classmethod
    def bind_runtime(cls, set_secrets: Callable[[Dict[str, str]], None], clear_secrets: Callable[[], None]) -> None:
        """Bind runtime callbacks so unlocked secrets can be pushed to the worker process."""
        global _set_secrets_cb, _clear_secrets_cb
        _set_secrets_cb = set_secrets
        _clear_secrets_cb = clear_secrets

    @classmethod
    def get_instance(cls, vault_path: Optional[Path] = None) -> "VaultSession":
        """Get or create the singleton session."""
        global _session_instance
        with _session_lock:
            if _session_instance is None:
                _session_instance = cls(vault_path)
            return _session_instance

    def status(self) -> Dict[str, Any]:
        """Return safe UI metadata: never returns plaintext values.

        A status read counts as activity: an unlocked, unexpired session has its
        last-activity timestamp refreshed. An expired session is auto-locked first.
        """
        with self._activity_lock:
            if self._unlocked:
                if self._is_expired():
                    self._do_lock()
                else:
                    self._last_activity = time.time()
        return self._build_status()

    def unlock(
        self,
        password: str = "",
        slot_answer: str = "",
        slot_id: str = "",
    ) -> Dict[str, Any]:
        """Unlock the vault with passphrase or question slot answer.

        Raises:
            VaultError: wrong password/answer (maps to HTTP 401)
            VaultRateLimitedError: too many failed attempts (maps to HTTP 429)
        """
        # Rate limit check before attempting unlock
        if _RateLimiter.is_limited(str(self._vault_path)):
            retry_after = _RateLimiter.get_retry_after(str(self._vault_path))
            raise VaultRateLimitedError(f"Too many failed attempts. Try again in {retry_after} seconds.")

        # Delegate to secret_vault backend
        try:
            secrets = vault_backend.unlock(
                self._vault_path,
                passphrase=password or None,
                slot_answer=slot_answer or None,
                slot_id=slot_id or None,
            )
        except vault_backend.VaultError as exc:
            _RateLimiter.record_failure(str(self._vault_path))
            raise VaultError(str(exc)) from exc

        # Success: clear rate limiter, store secrets, push to runtime
        _RateLimiter.clear(str(self._vault_path))
        with self._activity_lock:
            self._store = secrets
            self._unlocked = True
            self._last_activity = time.time()

        if _set_secrets_cb:
            try:
                _set_secrets_cb(secrets)
            except Exception:
                pass  # callbacks are best-effort

        return {"ok": True, "unlocked": True, "key_count": len(secrets)}

    def lock(self) -> Dict[str, Any]:
        """Lock the vault, wiping in-memory key material."""
        with self._activity_lock:
            self._do_lock()
        if _clear_secrets_cb:
            try:
                _clear_secrets_cb()
            except Exception:
                pass
        return {"ok": True, "locked": True}

    def is_unlocked(self) -> bool:
        """Check if vault is currently unlocked (respects auto-lock)."""
        with self._activity_lock:
            if self._unlocked and self._is_expired():
                self._do_lock()
            return self._unlocked

    def retry_after_seconds(self) -> int:
        """Seconds until the rate-limit window frees up (for the Retry-After header)."""
        return _RateLimiter.get_retry_after(str(self._vault_path))

    # ---- Internal helpers --------------------------------------------------------

    def _refresh_activity(self) -> None:
        """Update last-activity timestamp (called on status reads and unlock)."""
        with self._activity_lock:
            if self._unlocked:
                self._last_activity = time.time()

    def _is_expired(self) -> bool:
        """Check if the inactivity timeout has elapsed."""
        return (time.time() - self._last_activity) >= self._autolock_seconds

    def _do_lock(self) -> None:
        """Zero key material and mark locked."""
        self._store = {}
        self._unlocked = False
        self._last_activity = 0.0

    def _build_status(self) -> Dict[str, Any]:
        """Build the status dict with masked previews only."""
        exists = self._vault_path.is_file() and not self._vault_path.is_symlink()
        configured = False
        key_names_masked: List[str] = []
        internal_ai_enabled = read_internal_ai_enabled()

        if exists:
            try:
                info = vault_backend.status(self._vault_path)
                configured = info.get("configured", False)
                entries = info.get("entries", [])
                # Mask each key name: show first 4 and last 4 chars if long enough
                for name in entries:
                    if len(name) <= 8:
                        key_names_masked.append("****" + name[-4:] if len(name) > 4 else "********")
                    else:
                        key_names_masked.append(name[:4] + "*" * (len(name) - 8) + name[-4:])
            except Exception:
                configured = False

        return {
            "vault_unlocked": self._unlocked,
            "vault_exists": exists,
            "configured": configured,
            "key_names_masked": key_names_masked,
            "internal_ai_enabled": internal_ai_enabled,
            "autolock_seconds": self._autolock_seconds,
        }


# ---- Internal AI toggle ---------------------------------------------------------

_INTERNAL_AI_FILE = Path(__file__).resolve().parents[2] / "paper new nov" / "step0" / "runtime" / "internal_ai.enabled"


def read_internal_ai_enabled() -> bool:
    """Read the internal AI enabled flag from disk."""
    try:
        return _INTERNAL_AI_FILE.read_text(encoding="utf-8").strip() == "1"
    except Exception:
        return False


def write_internal_ai_enabled(enabled: bool) -> bool:
    """Write the internal AI enabled flag to disk."""
    try:
        _INTERNAL_AI_FILE.parent.mkdir(parents=True, exist_ok=True)
        _INTERNAL_AI_FILE.write_text("1" if enabled else "0", encoding="utf-8")
        return bool(enabled)
    except Exception:
        return False


# ---- Local Worker availability --------------------------------------------------

def local_worker_available() -> bool:
    """Check if a Local Worker process is running and healthy."""
    # Look for a PID file or health endpoint; for now check common port
    import socket
    try:
        with socket.create_connection(("127.0.0.1", 8089), timeout=0.5):
            return True
    except Exception:
        return False