#!/usr/bin/env python3
"""Canonical promotion tool. Enforces fail-closed gate check and atomic safe file promotion."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

spec_path = Path(__file__).resolve().parent.parent / 'work' / 'researcher-2' / 'governance' / 'check_gate.py'
if not spec_path.exists():
    print(f"FATAL: Gate check script not found at {spec_path}", file=sys.stderr)
    sys.exit(1)

import importlib.util
spec = importlib.util.spec_from_file_location('gate', spec_path)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

APPROVED_DEST_ROOTS = [
    Path('history/book/src'),
    Path('polity/book/src'),
    Path('economy/book/src'),
    Path('english/book/src'),
    Path('canonical')  # test root, guarded by --allow-test-canonical
]

# Canonical chapter mapping rules
CHAPTER_DEST_MAP = {
    'TEST_H01': Path('canonical/final.html'),
    'H16': Path('history/book/src/16-advent-europeans-expansion-v2.html'),
    'H17': Path('history/book/src/17-great-revolt-1857.html'),
    'H20': Path('history/book/src/20-gandhian-era-mass-movements.html'),
}

def promote(root: Path, manifest_path: Path, dest_path: Path = None, validate_only: bool = False, allow_test_canonical: bool = False) -> bool:
    root = root.resolve()
    manifest_path = manifest_path.resolve()
    
    if not manifest_path.exists():
        print(f"ERROR: Manifest file not found: {manifest_path}", file=sys.stderr)
        return False
        
    try:
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    except Exception as exc:
        print(f"ERROR: Failed to read manifest JSON: {exc}", file=sys.stderr)
        return False
        
    print(f"Running fail-closed gate check on manifest: {manifest_path.name}...")
    errors = gate.check(root, manifest)
    
    if errors:
        print("\n=======================================================", file=sys.stderr)
        print("GATE FAILED: Manifest validation rejected with errors:", file=sys.stderr)
        print("=======================================================", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return False
        
    print("Gate validation PASSED. Record integrity and absence of template boxes confirmed.")
    
    log_file = root / 'work' / 'canonical-promotions.log'
    log_file.parent.mkdir(parents=True, exist_ok=True)
    chapter_id = manifest.get('chapter_id')
    expected_hash = manifest.get('artifact', {}).get('sha256')
    
    if validate_only:
        print(f"VALIDATE-ONLY: Gate check passed for chapter {chapter_id}. No files copied.")
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"VALIDATED: chapter={chapter_id} manifest={manifest_path.name} sha256={expected_hash}\n")
        return True
        
    if not dest_path:
        print("ERROR: --dest is required for promotion. Use --validate-only to check manifest without copying.", file=sys.stderr)
        return False
        
    dest_path = dest_path.resolve()
    
    # Path traversal protection
    if not dest_path.is_relative_to(root):
        print(f"SECURITY ERROR: Destination {dest_path} is outside repository root {root}.", file=sys.stderr)
        return False
        
    rel_dest = dest_path.relative_to(root)
    allowed_root = any(rel_dest.is_relative_to(approved) for approved in APPROVED_DEST_ROOTS)
    if not allowed_root:
        print(f"POLICY ERROR: Destination {rel_dest} is not in approved canonical directories.", file=sys.stderr)
        return False

    # Guard test root against accidental production promotion
    if rel_dest.is_relative_to(Path('canonical')) and not allow_test_canonical:
        print(f"POLICY ERROR: Promotion to test path {rel_dest} requires --allow-test-canonical flag.", file=sys.stderr)
        return False
        
    # Chapter-to-target mapping check (fail closed on unmapped chapters)
    if chapter_id not in CHAPTER_DEST_MAP:
        print(f"POLICY ERROR: Unmapped chapter {chapter_id}. Canonical destination mapping is strictly required.", file=sys.stderr)
        return False

    expected_dest = root / CHAPTER_DEST_MAP[chapter_id]
    if dest_path != expected_dest:
        print(f"POLICY ERROR: Destination {rel_dest} does not match canonical mapping for {chapter_id} ({CHAPTER_DEST_MAP[chapter_id]}).", file=sys.stderr)
        return False
            
    source_rel = manifest.get('artifact', {}).get('path')
    if not source_rel:
        print("ERROR: Manifest missing artifact path.", file=sys.stderr)
        return False
    source_path = (root / source_rel).resolve()
    if not source_path.exists():
        print(f"ERROR: Source artifact not found: {source_path}", file=sys.stderr)
        return False
        
    # Read source data once into memory to eliminate check/copy race
    source_bytes = source_path.read_bytes()
    current_source_hash = hashlib.sha256(source_bytes).hexdigest()
    if current_source_hash != expected_hash:
        print(f"INTEGRITY ERROR: Source file changed on disk! Expected {expected_hash}, got {current_source_hash}", file=sys.stderr)
        return False
        
    # Atomic promotion via staging file in the target directory
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    temp_stage = dest_path.parent / f".tmp_{dest_path.name}_{os.getpid()}"
    
    try:
        temp_stage.write_bytes(source_bytes)
        staged_hash = hashlib.sha256(temp_stage.read_bytes()).hexdigest()
        if staged_hash != expected_hash:
            print(f"INTEGRITY ERROR: Staged byte hash mismatch! Expected {expected_hash}, got {staged_hash}", file=sys.stderr)
            temp_stage.unlink(missing_ok=True)
            return False
            
        # Atomic replacement: replaces dest_path without ever deleting it first
        os.replace(temp_stage, dest_path)
    except Exception as exc:
        temp_stage.unlink(missing_ok=True)
        print(f"ERROR during atomic file replacement: {exc}", file=sys.stderr)
        return False
        
    print(f"Successfully promoted {source_rel} to {rel_dest} (SHA256: {expected_hash[:16]}...)")
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"PROMOTED: chapter={chapter_id} manifest={manifest_path.name} sha256={expected_hash} dest={rel_dest}\n")
        
    return True

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest', type=Path, required=True, help="Path to verified manifest JSON")
    p.add_argument('--repo', type=Path, default=Path.cwd(), help="Path to repository root")
    p.add_argument('--dest', type=Path, default=None, help="Approved canonical target destination")
    p.add_argument('--validate-only', action='store_true', help="Validate manifest through gate without copying")
    p.add_argument('--allow-test-canonical', action='store_true', help="Allow promotion into test canonical/ directory")
    args = p.parse_args()
    
    success = promote(args.repo, args.manifest, args.dest, args.validate_only, args.allow_test_canonical)
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
