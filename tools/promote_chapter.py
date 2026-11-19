#!/usr/bin/env python3
"""Canonical promotion tool. Enforces fail-closed gate check via check_gate.py before promotion."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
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
    Path('canonical')  # allowed for testing
]

def promote(root: Path, manifest_path: Path, dest_path: Path = None, validate_only: bool = False) -> bool:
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
    
    if validate_only:
        print(f"VALIDATE-ONLY: Gate check passed for chapter {manifest.get('chapter_id')}. No files copied.")
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"VALIDATED: chapter={manifest.get('chapter_id')} manifest={manifest_path.name} sha256={manifest.get('artifact', {}).get('sha256')}\n")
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
    allowed = any(rel_dest.is_relative_to(approved) for approved in APPROVED_DEST_ROOTS)
    if not allowed:
        print(f"POLICY ERROR: Destination {rel_dest} is not in approved canonical directories: {[str(d) for d in APPROVED_DEST_ROOTS]}", file=sys.stderr)
        return False
        
    source_rel = manifest.get('artifact', {}).get('path')
    if not source_rel:
        print("ERROR: Manifest missing artifact path.", file=sys.stderr)
        return False
    source_path = (root / source_rel).resolve()
    if not source_path.exists():
        print(f"ERROR: Source artifact not found: {source_path}", file=sys.stderr)
        return False
        
    # Re-verify source hash immediately before copying
    current_source_hash = hashlib.sha256(source_path.read_bytes()).hexdigest()
    expected_hash = manifest.get('artifact', {}).get('sha256')
    if current_source_hash != expected_hash:
        print(f"INTEGRITY ERROR: Source file changed on disk between check and copy! Expected {expected_hash}, got {current_source_hash}", file=sys.stderr)
        return False
        
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source_path, dest_path)
    
    # Verify written destination hash
    dest_hash = hashlib.sha256(dest_path.read_bytes()).hexdigest()
    if dest_hash != expected_hash:
        print(f"INTEGRITY ERROR: Written destination hash mismatch! Expected {expected_hash}, got {dest_hash}", file=sys.stderr)
        dest_path.unlink(missing_ok=True)
        return False
        
    print(f"Successfully promoted {source_rel} to {rel_dest} (SHA256: {dest_hash[:16]}...)")
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"PROMOTED: chapter={manifest.get('chapter_id')} manifest={manifest_path.name} sha256={dest_hash} dest={rel_dest}\n")
        
    return True

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest', type=Path, required=True, help="Path to verified manifest JSON")
    p.add_argument('--repo', type=Path, default=Path.cwd(), help="Path to repository root")
    p.add_argument('--dest', type=Path, default=None, help="Approved canonical target destination")
    p.add_argument('--validate-only', action='store_true', help="Validate manifest through gate without copying")
    args = p.parse_args()
    
    success = promote(args.repo, args.manifest, args.dest, args.validate_only)
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
