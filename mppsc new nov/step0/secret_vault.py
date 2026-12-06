"""Portable encrypted secret vault for Step 0. Standard library only.

The vault is one authenticated encrypted blob on disk. Plaintext exists only in
server memory after an explicit unlock, and the browser never receives a value.
Entry NAMES are stored in the clear header so the UI can say which providers are
configured; every VALUE is encrypted.

Crypto: scrypt (n=2**14, r=8, p=1, dklen=64) derives a 32-byte encryption half
and a 32-byte MAC half. A random 32-byte master vault key encrypts the entry
values. The passphrase and each question slot wrap the same master key, so
answering ANY configured question unwraps the master key into server RAM for
that session only. The payload is XORed with an HMAC-SHA256 counter keystream,
and salt plus ciphertext are authenticated with HMAC-SHA256 before any
decryption happens. A wrong passphrase, a wrong answer, or a modified file
fails closed.

Question slots store ONLY non-sensitive question_id + prompt_label, a random
16-byte slot salt, and the scrypt-wrapped master vault key. No answer and no
master key is ever written to disk in plaintext.

CLI:
  python secret_vault.py init                create or replace the vault interactively
  python secret_vault.py status              print entry names only, never values
  python secret_vault.py unlock --slot q1    unlock using question slot (for testing)
"""
import base64
import getpass
import hashlib
import hmac
import json
import os
import re
import sys
import secrets
import time
from datetime import datetime, timezone
from pathlib import Path

VAULT_PATH = Path(__file__).resolve().parent.parent / "secrets.enc"
PROVIDER_KEYS = (
    "OPENROUTER_API_KEY",
    "GROQ_API_KEY",
    "GEMINI_API_KEY",
    "COARENA_API_KEY",
    "COMETAPI_API_KEY",
    "ORCAROUTER_API_KEY",
    "OPENCODE_API_KEY",
    "FREEPI_API_KEY",
    "CLINE_API_KEY",
    "DEEPAI_API_KEY",
    "RUNCRATE_API_KEY",
    "CUSTOM_AI_ENDPOINT",
    "CUSTOM_AI_API_KEY",
    "CUSTOM_AI_MODEL",
)
KDF = dict(name="scrypt", n=16384, r=8, p=1, dklen=64)
STREAM_LABEL = b"step0-vault-stream-v1"
TAG_LABEL = b"step0-vault-tag-v1"
MASTER_LABEL = b"step0-vault-master-v1"
SLOT_LABEL = b"step0-vault-slot-v1"
MAX_VAULT_BYTES = 65536
MIN_PASSPHRASE = 6
MASTER_KEY_BYTES = 32
SLOT_SALT_BYTES = 16
ENTRY_NAME = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
SLOT_ID_NAME = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
QUESTION_ID_NAME = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
PROMPT_LABEL_MAX = 200
MAX_FAILED_ATTEMPTS = 5
RATE_LIMIT_WINDOW = 60


class VaultError(Exception):
    """Fixed, value-free vault failure."""


class RateLimiter:
    """In-memory rate limiter for failed unlock attempts per vault path."""

    _failures = {}

    @classmethod
    def record_failure(cls, path):
        key = str(path)
        now = time.time()
        if key not in cls._failures:
            cls._failures[key] = []
        cls._failures[key].append(now)
        cls._cleanup(key, now)

    @classmethod
    def is_limited(cls, path):
        key = str(path)
        now = time.time()
        cls._cleanup(key, now)
        return len(cls._failures.get(key, [])) >= MAX_FAILED_ATTEMPTS

    @classmethod
    def _cleanup(cls, key, now):
        if key in cls._failures:
            cls._failures[key] = [t for t in cls._failures[key] if now - t < RATE_LIMIT_WINDOW]

    @classmethod
    def clear(cls, path):
        key = str(path)
        if key in cls._failures:
            del cls._failures[key]


def _now():
    return datetime.now(timezone.utc).isoformat()


def _b64(value):
    return base64.b64encode(value).decode("ascii")


def _unb64(text):
    try:
        return base64.b64decode(str(text).encode("ascii"), validate=True)
    except (ValueError, UnicodeEncodeError):
        raise VaultError("Vault file is damaged.") from None


def _derive(passphrase, salt):
    try:
        raw = hashlib.scrypt(passphrase.encode("utf-8"), salt=salt, n=KDF["n"], r=KDF["r"], p=KDF["p"], dklen=KDF["dklen"])
    except (ValueError, MemoryError):
        raise VaultError("Passphrase could not be processed.") from None
    return raw[:32], raw[32:]


def _xor_stream(mac_key, data):
    out = bytearray(len(data))
    counter = 0
    position = 0
    while position < len(data):
        block = hmac.new(mac_key, STREAM_LABEL + counter.to_bytes(8, "big"), hashlib.sha256).digest()
        take = min(len(block), len(data) - position)
        for index in range(take):
            out[position + index] = data[position + index] ^ block[index]
        position += take
        counter += 1
    return bytes(out)


def _tag(mac_key, salt, ciphertext, extra=b""):
    return hmac.new(mac_key, TAG_LABEL + salt + ciphertext + extra, hashlib.sha256).digest()


def _wrap_key(master_key, answer, salt):
    """Encrypt master key with answer-derived key using scrypt + XOR wrapping + HMAC tag.
    Returns base64-encoded wrapped key (ciphertext + tag).
    """
    if len(master_key) > MASTER_KEY_BYTES:
        raise VaultError("Value too large to wrap.")
    wrapping_key, _ = _derive(answer, salt)
    out = bytearray(len(master_key))
    counter = 0
    position = 0
    while position < len(master_key):
        block = hmac.new(wrapping_key, SLOT_LABEL + counter.to_bytes(8, "big"), hashlib.sha256).digest()
        take = min(len(block), len(master_key) - position)
        for index in range(take):
            out[position + index] = master_key[position + index] ^ block[index]
        position += take
        counter += 1
    ciphertext = bytes(out)
    tag = hmac.new(wrapping_key, SLOT_LABEL + salt + ciphertext, hashlib.sha256).digest()
    return _b64(ciphertext + tag)


def _unwrap_key(wrapped_b64, answer, salt):
    """Decrypt master key with answer-derived key. Returns raw master key bytes."""
    try:
        wrapped = _unb64(wrapped_b64)
    except VaultError:
        raise VaultError("Invalid wrapped key format.") from None
    if len(wrapped) != MASTER_KEY_BYTES + 32:
        raise VaultError("Wrapped key size mismatch.")
    ciphertext = wrapped[:MASTER_KEY_BYTES]
    expected_tag = wrapped[MASTER_KEY_BYTES:]
    wrapping_key, _ = _derive(answer, salt)
    tag = hmac.new(wrapping_key, SLOT_LABEL + salt + ciphertext, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected_tag):
        raise VaultError("Wrapped key authentication failed.")
    out = bytearray(len(ciphertext))
    counter = 0
    position = 0
    while position < len(ciphertext):
        block = hmac.new(wrapping_key, SLOT_LABEL + counter.to_bytes(8, "big"), hashlib.sha256).digest()
        take = min(len(block), len(ciphertext) - position)
        for index in range(take):
            out[position + index] = ciphertext[position + index] ^ block[index]
        position += take
        counter += 1
    return bytes(out)


def _canonical_questions(questions):
    """Canonical JSON for question slots so the tag authenticates slot metadata."""
    clean = []
    for slot in questions or []:
        if not isinstance(slot, dict):
            continue
        clean.append({
            "slot_id": str(slot.get("slot_id", "")),
            "question_id": str(slot.get("question_id", "")),
            "prompt_label": str(slot.get("prompt_label", "")),
        })
    return json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _clean_entries(values):
    clean = {}
    for name, value in (values or {}).items():
        key = str(name).strip()
        secret = str(value or "").strip()
        if not ENTRY_NAME.match(key) or not secret or len(secret) > 4096:
            continue
        clean[key] = secret
    return clean


def _validate_questions(questions):
    """Validate and normalize question slot metadata. Answers are never stored."""
    if questions is None:
        return []
    if not isinstance(questions, list):
        raise VaultError("Questions must be a list.")
    seen_ids = set()
    clean = []
    for slot in questions:
        if not isinstance(slot, dict):
            raise VaultError("Each question slot must be an object.")
        slot_id = str(slot.get("slot_id", "")).strip()
        question_id = str(slot.get("question_id", "")).strip()
        prompt_label = str(slot.get("prompt_label", "")).strip()
        answer = slot.get("__answer__", "")
        if not SLOT_ID_NAME.match(slot_id):
            raise VaultError("Invalid slot_id. Use letters, digits, dot, dash or underscore only.")
        if not QUESTION_ID_NAME.match(question_id):
            raise VaultError("Invalid question_id. Use letters, digits, dot, dash or underscore only.")
        if not prompt_label or len(prompt_label) > PROMPT_LABEL_MAX:
            raise VaultError("Prompt label must be 1 to " + str(PROMPT_LABEL_MAX) + " characters.")
        if slot_id in seen_ids:
            raise VaultError("Duplicate slot_id: " + slot_id)
        seen_ids.add(slot_id)
        clean.append(dict(slot_id=slot_id, question_id=question_id, prompt_label=prompt_label, __answer__=answer))
    return clean


def canonical_questions(questions):
    """Return canonical JSON bytes of validated questions sorted by slot_id for tag authentication."""
    clean = _validate_questions(questions)
    cleaned = [{"slot_id": q["slot_id"], "question_id": q["question_id"], "prompt_label": q["prompt_label"]} for q in clean]
    cleaned.sort(key=lambda x: x["slot_id"])
    return json.dumps(cleaned, sort_keys=True, separators=(",", ":")).encode("utf-8")


def seal(path, passphrase, values, questions=None):
    """Encrypt entries into one authenticated blob, replacing the previous file atomically.

    A random 32-byte master vault key encrypts the entry values. The passphrase
    wraps the master key, and each question slot wraps the same master key with
    scrypt(answer + slot_salt). No answer or master key is written in plaintext.
    """
    if not isinstance(passphrase, str) or len(passphrase) < MIN_PASSPHRASE:
        raise VaultError("Passphrase must be at least " + str(MIN_PASSPHRASE) + " characters.")
    entries = _clean_entries(values)
    if not entries:
        raise VaultError("No secrets were supplied.")
    question_slots = _validate_questions(questions)
    master_key = secrets.token_bytes(MASTER_KEY_BYTES)
    payload = json.dumps(dict(entries=entries, updated_at=_now()), sort_keys=True).encode("utf-8")
    salt = os.urandom(16)
    enc_key, mac_key = _derive(passphrase, salt)
    ciphertext = _xor_stream(master_key, payload)
    master_wrapped = _wrap_key(master_key, passphrase, salt)
    wrapped_questions = []
    for slot in question_slots:
        slot_salt = secrets.token_bytes(SLOT_SALT_BYTES)
        answer = slot.get("__answer__", "")
        if not answer:
            raise VaultError("Answer required for slot " + slot["slot_id"])
        if len(answer) < MIN_PASSPHRASE:
            raise VaultError("Answer for " + slot["slot_id"] + " must be at least " + str(MIN_PASSPHRASE) + " characters.")
        wrapped = _wrap_key(master_key, answer, slot_salt)
        wrapped_questions.append(dict(
            slot_id=slot["slot_id"],
            question_id=slot["question_id"],
            prompt_label=slot["prompt_label"],
            salt=_b64(slot_salt),
            wrapped=wrapped,
        ))
    tag_extra = _unb64(master_wrapped) + canonical_questions(question_slots)
    tag = _tag(master_key, salt, ciphertext, tag_extra)
    document = dict(version=2, kdf=dict(KDF, salt=_b64(salt)), master_wrapped=master_wrapped,
                    entries=sorted(entries), cipher="hmac-sha256-ctr",
                    ciphertext=_b64(ciphertext), tag=_b64(tag),
                    questions=wrapped_questions, updated_at=_now())
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temp = target.with_name(target.name + ".tmp")
    try:
        temp.write_text(json.dumps(document, indent=2, sort_keys=True), encoding="utf-8")
        try:
            os.chmod(temp, 0o600)
        except OSError:
            pass
        os.replace(temp, target)
    finally:
        try:
            temp.unlink()
        except OSError:
            pass
    return dict(configured=True, entries=sorted(entries), questions=[
        dict(slot_id=q["slot_id"], question_id=q["question_id"], prompt_label=q["prompt_label"])
        for q in wrapped_questions
    ], bytes=target.stat().st_size)


def _document(path):
    target = Path(path)
    try:
        if target.is_symlink() or not target.is_file():
            raise VaultError("No vault is configured.")
        if target.stat().st_size > MAX_VAULT_BYTES:
            raise VaultError("Vault file is larger than expected.")
        text = target.read_text(encoding="utf-8", errors="replace")
    except OSError:
        raise VaultError("No vault is configured.") from None
    try:
        document = json.loads(text)
    except ValueError:
        raise VaultError("Vault file is damaged.") from None
    if not isinstance(document, dict) or document.get("cipher") != "hmac-sha256-ctr":
        raise VaultError("Unsupported vault format.")
    version = document.get("version")
    if version not in (1, 2):
        raise VaultError("Unsupported vault format version.")
    return document


def status(path=None):
    """Names and question-slot metadata only. Never returns a secret, passphrase or answer."""
    target = Path(path or VAULT_PATH)
    if not target.is_file() or target.is_symlink():
        return dict(configured=False, entries=[], questions=[], bytes=0, updated_at=None)
    try:
        document = _document(target)
    except VaultError:
        return dict(configured=False, entries=[], questions=[], bytes=0, updated_at=None, error="Vault file is unreadable.")
    names = document.get("entries")
    names = sorted(str(name) for name in names) if isinstance(names, list) else []
    questions = document.get("questions")
    if isinstance(questions, list):
        questions = [
            dict(slot_id=str(q.get("slot_id", "")),
                 question_id=str(q.get("question_id", "")),
                 prompt_label=str(q.get("prompt_label", "")))
            for q in questions if isinstance(q, dict)
        ]
    else:
        questions = []
    return dict(configured=True, entries=names, questions=questions,
                bytes=target.stat().st_size, updated_at=document.get("updated_at"),
                version=document.get("version"))


def unlock(path, passphrase=None, slot_answer=None, slot_id=None):
    """Verify the tag, then decrypt. Returns {entry_name: value}; raises VaultError.

    Accepts either:
    - passphrase: the main vault passphrase
    - slot_answer + slot_id: a question slot answer and its slot_id
    """
    if RateLimiter.is_limited(path):
        raise VaultError("Too many failed attempts. Try again later.")
    if not passphrase and not (slot_answer and slot_id):
        raise VaultError("Enter the vault passphrase or a question slot answer.")
    if passphrase and (slot_answer or slot_id):
        raise VaultError("Provide either passphrase or slot answer, not both.")
    if passphrase:
        if not isinstance(passphrase, str) or not passphrase:
            raise VaultError("Enter the vault passphrase.")
        if len(passphrase) > 4096:
            raise VaultError("Passphrase is too long.")
    if slot_answer:
        if not isinstance(slot_answer, str) or not slot_answer:
            raise VaultError("Enter the question slot answer.")
        if len(slot_answer) > 4096:
            raise VaultError("Answer is too long.")
    if slot_id:
        if not isinstance(slot_id, str) or not SLOT_ID_NAME.match(slot_id):
            raise VaultError("Invalid slot_id.")

    document = _document(path)
    kdf = document.get("kdf")
    if not isinstance(kdf, dict) or kdf.get("name") != "scrypt":
        raise VaultError("Unsupported vault format.")
    try:
        salt = _unb64(kdf.get("salt"))
        ciphertext = _unb64(document.get("ciphertext"))
        expected = _unb64(document.get("tag"))
    except (TypeError, ValueError):
        raise VaultError("Vault file is damaged.") from None
    if len(salt) != 16 or not ciphertext or len(ciphertext) > MAX_VAULT_BYTES or len(expected) != 32:
        raise VaultError("Vault file is damaged.")
    try:
        n = int(kdf.get("n")); r = int(kdf.get("r")); p = int(kdf.get("p")); dklen = int(kdf.get("dklen"))
    except (TypeError, ValueError):
        raise VaultError("Vault file is damaged.") from None
    if n > 262144 or r > 16 or p > 4 or dklen != 64:
        raise VaultError("Vault parameters are outside the supported range.")

    version = document.get("version", 2)
    master_key = None
    if passphrase:
        try:
            raw = hashlib.scrypt(passphrase.encode("utf-8"), salt=salt, n=n, r=r, p=p, dklen=dklen)
        except (ValueError, MemoryError):
            RateLimiter.record_failure(path)
            raise VaultError("Passphrase could not be processed.") from None
        wrapping_key, mac_key = raw[:32], raw[32:]
        if version == 1:
            # Version 1: unwrap master_key using old symmetric format (no HMAC tag)
            try:
                master_wrapped_b64 = document.get("master_wrapped", "")
                master_wrapped = _unb64(master_wrapped_b64) if isinstance(master_wrapped_b64, str) else b""
                out = bytearray(len(master_wrapped))
                counter = 0
                position = 0
                while position < len(master_wrapped):
                    block = hmac.new(wrapping_key, MASTER_LABEL + counter.to_bytes(8, "big"), hashlib.sha256).digest()
                    take = min(len(block), len(master_wrapped) - position)
                    for index in range(take):
                        out[position + index] = master_wrapped[position + index] ^ block[index]
                    position += take
                    counter += 1
                master_key = bytes(out)
            except (VaultError, ValueError):
                RateLimiter.record_failure(path)
                raise VaultError("The passphrase is wrong, or the vault file was modified.")
        else:
            try:
                master_key = _unwrap_key(document.get("master_wrapped"), passphrase, salt)
            except VaultError:
                RateLimiter.record_failure(path)
                raise VaultError("The passphrase is wrong, or the vault file was modified.")
    else:
        if version != 2:
            RateLimiter.record_failure(path)
            raise VaultError("Question slots require vault version 2.")
        questions = document.get("questions")
        if not isinstance(questions, list):
            RateLimiter.record_failure(path)
            raise VaultError("No question slots configured.")
        slot = None
        for q in questions:
            if isinstance(q, dict) and q.get("slot_id") == slot_id:
                slot = q
                break
        if not slot:
            RateLimiter.record_failure(path)
            raise VaultError("Slot not found.")
        try:
            slot_salt = _unb64(slot.get("salt"))
            master_key = _unwrap_key(slot.get("wrapped"), slot_answer, slot_salt)
        except VaultError:
            RateLimiter.record_failure(path)
            raise VaultError("The answer is wrong, or the vault file was modified.")

    # Verify the authenticated tag with the unwrapped master key.
    # The tag covers salt + ciphertext + master_wrapped + question-slot metadata.
    if version == 1:
        tag_key = mac_key
        master_wrapped_b64 = document.get("master_wrapped", "")
        tag_extra = _unb64(master_wrapped_b64) if isinstance(master_wrapped_b64, str) else b""
    else:
        tag_key = master_key
        master_wrapped_b64 = document.get("master_wrapped", "")
        questions = document.get("questions", [])
        tag_extra = (_unb64(master_wrapped_b64) if isinstance(master_wrapped_b64, str) else b"") + canonical_questions(questions)
    if not hmac.compare_digest(
        _tag(tag_key, salt, ciphertext, tag_extra),
        expected):
        RateLimiter.record_failure(path)
        raise VaultError("The passphrase or answer is wrong, or the vault file was modified.")

    RateLimiter.clear(path)
    try:
        payload = json.loads(_xor_stream(master_key, ciphertext).decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        raise VaultError("Vault payload could not be read.") from None
    entries = payload.get("entries") if isinstance(payload, dict) else None
    if not isinstance(entries, dict):
        raise VaultError("Vault payload could not be read.")
    clean = _clean_entries(entries)
    if sorted(clean) != sorted(document.get("entries") or []):
        raise VaultError("Vault header and payload do not agree.")
    return clean


def _prompt_passphrase(confirm):
    first = getpass.getpass("Vault passphrase (not echoed): ")
    if len(first) < MIN_PASSPHRASE:
        print("Passphrase must be at least " + str(MIN_PASSPHRASE) + " characters.")
        return None
    if confirm:
        second = getpass.getpass("Repeat the passphrase: ")
        if first != second:
            print("The passphrases do not match.")
            return None
    return first


def _prompt_question_slots():
    """Interactively prompt for 1-3 question slots. Returns list of slot dicts with __answer__."""
    print("\nOptional: Add 1-3 question slots for alternative unlock.")
    print("Each slot uses a personal question (e.g., \"Mother's maiden name\").")
    print("Press Enter at 'Prompt label' to skip adding more slots.\n")
    slots = []
    for i in range(1, 4):
        prompt_label = input("Slot " + str(i) + " prompt label (blank to skip): ").strip()
        if not prompt_label:
            if i == 1:
                print("No question slots added.")
            break
        if len(prompt_label) > PROMPT_LABEL_MAX:
            print("Prompt label too long (max " + str(PROMPT_LABEL_MAX) + " chars).")
            continue
        question_id = "q" + str(i)
        slot_id = "slot" + str(i)
        while True:
            answer = getpass.getpass("Slot " + str(i) + " answer (not echoed, min " + str(MIN_PASSPHRASE) + " chars): ")
            if len(answer) < MIN_PASSPHRASE:
                print("Answer must be at least " + str(MIN_PASSPHRASE) + " characters.")
                continue
            confirm = getpass.getpass("Repeat the answer: ")
            if answer != confirm:
                print("Answers do not match.")
                continue
            break
        slots.append(dict(
            slot_id=slot_id,
            question_id=question_id,
            prompt_label=prompt_label,
            __answer__=answer
        ))
        print("Slot '" + prompt_label + "' added.\n")
    return slots


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    command = args[0] if args else "status"
    path = Path(args[1]).resolve() if len(args) > 1 else VAULT_PATH
    if command == "status":
        info = status(path)
        print("Vault file: " + str(path))
        if not info["configured"]:
            print("Configured: no. Run: python secret_vault.py init")
            return 0
        print("Configured: yes. Entries: " + (", ".join(info["entries"]) or "none"))
        if info.get("questions"):
            print("Question slots:")
            for q in info["questions"]:
                print("  " + q["slot_id"] + " (" + q["question_id"] + "): " + q["prompt_label"])
        print("Updated: " + str(info.get("updated_at")))
        return 0
    if command == "unlock":
        slot_id = None
        if "--slot" in args:
            try:
                idx = args.index("--slot")
                slot_id = args[idx + 1]
                if not SLOT_ID_NAME.match(slot_id):
                    print("Invalid slot_id. Use letters, digits, dot, dash or underscore only.")
                    return 2
            except (IndexError, ValueError):
                print("Usage: python secret_vault.py unlock --slot <slot_id> [vault_path]")
                return 2
        print("Unlocking vault" + (" using slot " + slot_id if slot_id else "") + "...")
        try:
            if slot_id:
                answer = getpass.getpass("Question answer (not echoed): ")
                result = unlock(path, slot_answer=answer, slot_id=slot_id)
            else:
                passphrase = getpass.getpass("Vault passphrase (not echoed): ")
                result = unlock(path, passphrase=passphrase)
        except VaultError as error:
            print("Unlock failed: " + str(error))
            return 1
        print("Unlocked successfully. Entries: " + ", ".join(sorted(result.keys())))
        for name, value in result.items():
            print(name + "=" + value)
        return 0
    if command != "init":
        print("Usage: python secret_vault.py init | status | unlock --slot <slot_id> [vault_path]")
        return 2
    print("Create or replace the encrypted Step 0 vault. Values are never echoed.")
    passphrase = _prompt_passphrase(confirm=True)
    if not passphrase:
        return 1
    values = {}
    for name in PROVIDER_KEYS:
        value = getpass.getpass(name + " (blank to skip): ")
        if value.strip():
            values[name] = value.strip()
    while True:
        name = input("Extra secret name (blank to finish): ").strip()
        if not name:
            break
        if not ENTRY_NAME.match(name):
            print("Use letters, digits, dot, dash or underscore only.")
            continue
        value = getpass.getpass(name + " value (not echoed): ")
        if value.strip():
            values[name] = value.strip()
    if not values:
        print("No secrets entered; nothing was written.")
        return 1
    question_slots = _prompt_question_slots()
    try:
        result = seal(path, passphrase, values, question_slots)
        unlocked = unlock(path, passphrase)
    except VaultError as error:
        print("Vault was not saved: " + str(error))
        return 1
    if sorted(unlocked) != result["entries"]:
        print("Vault verification failed; check the file before using it.")
        return 1
    print("Saved " + str(len(result["entries"])) + " encrypted entry(ies) to " + str(path) + ".")
    print("Entries: " + ", ".join(result["entries"]))
    if result.get("questions"):
        print("Question slots:")
        for q in result["questions"]:
            print("  " + q["slot_id"] + " (" + q["question_id"] + "): " + q["prompt_label"])
    print("Plaintext was never written to disk. Unlock it from the AI Review tab.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())