"""Portable encrypted secret vault for Step 0. Standard library only.

The vault is one authenticated encrypted blob on disk. Plaintext exists only in
server memory after an explicit unlock, and the browser never receives a value.
Entry NAMES are stored in the clear header so the UI can say which providers are
configured; every VALUE is encrypted.

Crypto: scrypt (n=2**14, r=8, p=1, dklen=64) derives a 32-byte encryption half
and a 32-byte MAC half. The payload is XORed with an HMAC-SHA256 counter
keystream, and salt plus ciphertext are authenticated with HMAC-SHA256 before
any decryption happens. A wrong passphrase or a modified file fails closed.

CLI:
  python secret_vault.py init     create or replace the vault interactively
  python secret_vault.py status   print entry names only, never values
"""
import base64
import getpass
import hashlib
import hmac
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

VAULT_PATH = Path(__file__).resolve().parent.parent / "secrets.enc"
PROVIDER_KEYS = ("OPENROUTER_API_KEY", "GROQ_API_KEY", "GEMINI_API_KEY")
KDF = dict(name="scrypt", n=16384, r=8, p=1, dklen=64)
STREAM_LABEL = b"step0-vault-stream-v1"
TAG_LABEL = b"step0-vault-tag-v1"
MAX_VAULT_BYTES = 65536
MIN_PASSPHRASE = 8
ENTRY_NAME = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")


class VaultError(Exception):
    """Fixed, value-free vault failure."""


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


def _tag(mac_key, salt, ciphertext):
    return hmac.new(mac_key, TAG_LABEL + salt + ciphertext, hashlib.sha256).digest()


def _clean_entries(values):
    clean = {}
    for name, value in (values or {}).items():
        key = str(name).strip()
        secret = str(value or "").strip()
        if not ENTRY_NAME.match(key) or not secret or len(secret) > 4096:
            continue
        clean[key] = secret
    return clean


def seal(path, passphrase, values):
    """Encrypt entries into one authenticated blob, replacing the previous file atomically."""
    if not isinstance(passphrase, str) or len(passphrase) < MIN_PASSPHRASE:
        raise VaultError("Passphrase must be at least " + str(MIN_PASSPHRASE) + " characters.")
    entries = _clean_entries(values)
    if not entries:
        raise VaultError("No secrets were supplied.")
    payload = json.dumps(dict(entries=entries, updated_at=_now()), sort_keys=True).encode("utf-8")
    salt = os.urandom(16)
    enc_key, mac_key = _derive(passphrase, salt)
    ciphertext = _xor_stream(enc_key, payload)
    document = dict(version=1, kdf=dict(KDF, salt=_b64(salt)), entries=sorted(entries),
                    cipher="hmac-sha256-ctr", ciphertext=_b64(ciphertext),
                    tag=_b64(_tag(mac_key, salt, ciphertext)), updated_at=_now())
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
    return dict(configured=True, entries=sorted(entries), bytes=target.stat().st_size)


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
    if not isinstance(document, dict) or document.get("version") != 1 or document.get("cipher") != "hmac-sha256-ctr":
        raise VaultError("Unsupported vault format.")
    return document


def status(path=None):
    """Names only. Never returns a secret or the passphrase."""
    target = Path(path or VAULT_PATH)
    if not target.is_file() or target.is_symlink():
        return dict(configured=False, entries=[], bytes=0, updated_at=None)
    try:
        document = _document(target)
    except VaultError:
        return dict(configured=False, entries=[], bytes=0, updated_at=None, error="Vault file is unreadable.")
    names = document.get("entries")
    names = sorted(str(name) for name in names) if isinstance(names, list) else []
    return dict(configured=True, entries=names, bytes=target.stat().st_size, updated_at=document.get("updated_at"))


def unlock(path, passphrase):
    """Verify the tag, then decrypt. Returns {entry_name: value}; raises VaultError."""
    if not isinstance(passphrase, str) or not passphrase:
        raise VaultError("Enter the vault passphrase.")
    if len(passphrase) > 4096:
        raise VaultError("Passphrase is too long.")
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
    try:
        raw = hashlib.scrypt(passphrase.encode("utf-8"), salt=salt, n=n, r=r, p=p, dklen=dklen)
    except (ValueError, MemoryError):
        raise VaultError("Passphrase could not be processed.") from None
    enc_key, mac_key = raw[:32], raw[32:]
    if not hmac.compare_digest(_tag(mac_key, salt, ciphertext), expected):
        raise VaultError("The passphrase is wrong, or the vault file was modified.")
    try:
        payload = json.loads(_xor_stream(enc_key, ciphertext).decode("utf-8"))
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
        print("Updated: " + str(info.get("updated_at")))
        return 0
    if command != "init":
        print("Usage: python secret_vault.py init | status [vault_path]")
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
    try:
        result = seal(path, passphrase, values)
        unlocked = unlock(path, passphrase)
    except VaultError as error:
        print("Vault was not saved: " + str(error))
        return 1
    if sorted(unlocked) != result["entries"]:
        print("Vault verification failed; check the file before using it.")
        return 1
    print("Saved " + str(len(result["entries"])) + " encrypted entry(ies) to " + str(path) + ".")
    print("Entries: " + ", ".join(result["entries"]))
    print("Plaintext was never written to disk. Unlock it from the AI Review tab.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
