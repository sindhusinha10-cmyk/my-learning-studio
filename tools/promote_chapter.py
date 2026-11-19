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

def promote(root: Path, manifest_path: Path, dest_path: Path = None) -> bool:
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
        print("PROMOTION BLOCKED: Gate validation failed with errors:", file=sys.stderr)
        print("=======================================================", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return False
        
    print("Gate validation PASSED. Record integrity and absence of template boxes confirmed.")
    
    if dest_path:
        dest_path = dest_path.resolve()
        source_rel = manifest.get('artifact', {}).get('path')
        if not source_rel:
            print("ERROR: Manifest missing artifact path.", file=sys.stderr)
            return False
        source_path = root / source_rel
        if not source_path.exists():
            print(f"ERROR: Source artifact not found: {source_path}", file=sys.stderr)
            return False
            
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, dest_path)
        print(f"Successfully promoted {source_rel} to {dest_path}")
        
    log_file = root / 'work' / 'canonical-promotions.log'
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"PROMOTED: chapter={manifest.get('chapter_id')} manifest={manifest_path.name} sha256={manifest.get('artifact', {}).get('sha256')}\n")
        
    return True

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest', type=Path, required=True, help="Path to verified manifest JSON")
    p.add_argument('--repo', type=Path, default=Path.cwd(), help="Path to repository root")
    p.add_argument('--dest', type=Path, default=None, help="Optional canonical target destination")
    args = p.parse_args()
    
    success = promote(args.repo, args.manifest, args.dest)
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
