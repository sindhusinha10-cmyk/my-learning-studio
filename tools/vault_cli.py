#!/usr/bin/env python3
"""Password-protected encrypted vault CLI for local secrets.

Usage:
    python tools/vault_cli.py encrypt --in secrets.env --out secrets.env.enc
    python tools/vault_cli.py verify --vault secrets.env.enc
    python tools/vault_cli.py check-gitignore
"""
from __future__ import annotations

import argparse
import getpass
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from studio.security.vault import (
    DEFAULT_ITERATIONS,
    VaultError,
    VaultLockedError,
    VaultManager,
    encrypt_bytes,
)


def _prompt_password(confirm: bool = True) -> str:
    password = getpass.getpass("Enter master password: ")
    if not password:
        raise VaultError("master password must not be empty")
    if confirm:
        confirm_pw = getpass.getpass("Confirm master password: ")
        if password != confirm_pw:
            raise VaultError("password confirmation did not match")
    return password


def cmd_encrypt(args: argparse.Namespace) -> int:
    src = pathlib.Path(args.in_)
    if not src.is_file():
        print(f"[vault_cli] input file not found: {src}", file=sys.stderr)
        return 1
    password = _prompt_password(confirm=True)
    plaintext = src.read_bytes()
    blob = encrypt_bytes(plaintext, password, DEFAULT_ITERATIONS)
    out_path = pathlib.Path(args.out)
    out_path.write_bytes(blob)
    print(f"[vault_cli] encrypted {src} -> {out_path} ({len(blob)} bytes)")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    vault_path = pathlib.Path(args.vault)
    if not vault_path.is_file():
        print(f"[vault_cli] vault file not found: {vault_path}", file=sys.stderr)
        return 1
    password = _prompt_password(confirm=False)
    manager = VaultManager(vault_path)
    try:
        manager.unlock(password)
    except VaultError as exc:
        print(f"[vault_cli] unlock failed: {exc}", file=sys.stderr)
        return 1
    status = manager.get_masked_status()
    manager.lock()
    print(f"[vault_cli] vault: {status['path']}")
    print(f"[vault_cli] unlocked: {status['unlocked']} key_count: {status['key_count']}")
    print("[vault_cli] keys (masked, never plaintext):")
    for key in sorted(status["keys"]):
        print(f"  {key} = {status['keys'][key]}")
    return 0


def _load_gitignore() -> list[str]:
    gi = REPO_ROOT / ".gitignore"
    patterns: list[str] = []
    if gi.is_file():
        for line in gi.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            patterns.append(line)
    return patterns


def _matches(pattern: str, name: str) -> bool:
    import fnmatch

    return fnmatch.fnmatch(name, pattern)


def cmd_check_gitignore(args: argparse.Namespace) -> int:
    patterns = _load_gitignore()
    plaintext_names = ["secrets.env", ".env", ".env.keys"]
    enc_name = "secrets.env.enc"

    blocked: dict[str, bool] = {}
    for name in plaintext_names + [enc_name]:
        blocked[name] = any(_matches(p, name) for p in patterns)

    print("[vault_cli] check-gitignore report")
    print(f"[vault_cli] .gitignore patterns loaded: {len(patterns)}")
    for name in plaintext_names:
        print(f"[vault_cli] {name}: blocked={blocked[name]}")
    print(f"[vault_cli] {enc_name}: blocked={blocked[enc_name]} (trackable={not blocked[enc_name]})")

    ok = all(blocked[n] for n in ["secrets.env", ".env"])
    return 0 if ok else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Password-protected encrypted vault CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_enc = sub.add_parser("encrypt", help="Encrypt a plaintext secrets file")
    p_enc.add_argument("--in", dest="in_", required=True, help="Plaintext input file")
    p_enc.add_argument("--out", required=True, help="Encrypted output file")
    p_enc.set_defaults(func=cmd_encrypt)

    p_ver = sub.add_parser("verify", help="Verify/decrypt a vault in RAM and print masked status")
    p_ver.add_argument("--vault", required=True, help="Encrypted vault file")
    p_ver.set_defaults(func=cmd_verify)

    p_gi = sub.add_parser("check-gitignore", help="Check .gitignore coverage for secrets files")
    p_gi.set_defaults(func=cmd_check_gitignore)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
