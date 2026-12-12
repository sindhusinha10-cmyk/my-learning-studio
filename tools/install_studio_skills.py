"""Install the 16 Studio skills from .studio/skills into a target skills directory.

Stdlib only.

Usage:
  python tools/install_studio_skills.py --verify
  python tools/install_studio_skills.py --dry-run
  python tools/install_studio_skills.py --target %LOCALAPPDATA%/studio-skills [--force]

Safety: refuses to write inside the repo tree or a system directory.
"""

import argparse
import os
import shutil
import sys

# The 16 required topics -> canonical source file names under .studio/skills/.
TOPICS = [
    ("Step 0 Ingest/OCR/Quarantine", "step0-ingest-ocr-quarantine.md"),
    ("Step 1 TOC/Coverage", "step1-toc-coverage.md"),
    ("Step 2 Claims/Evidence", "step2-claims-evidence.md"),
    ("Step 2.5 Pilot Calibration", "step2-5-pilot-calibration.md"),
    ("Step 3 Book Craft", "step3-book-craft.md"),
    ("Step 4 Print/Editorial Assembly", "step4-print-editorial-assembly.md"),
    ("Step 5 Release/Provenance", "step5-release-provenance.md"),
    ("Visual SVG Composer", "visual-svg-composer.md"),
    ("Map & Choropleth Builder", "map-choropleth-builder.md"),
    ("Current Affairs Sidecar Research", "current-affairs-sidecar-research.md"),
    ("MPPSC/UPSC Pedagogy & S-Transfer", "mppsc-upsc-pedagogy-s-transfer.md"),
    ("QA & Judging", "qa-and-judging.md"),
    ("Webapp Engineering", "webapp-engineering.md"),
    ("Zero-Dash & Governance Guards", "zero-dash-governance-guards.md"),
    ("Owner Work Inbox Execution", "owner-work-inbox-execution.md"),
    ("Multi-Agent Handoff Hygiene", "multi-agent-handoff-hygiene.md"),
]

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_DIR = os.path.join(REPO_ROOT, ".studio", "skills")


def default_target():
    """A local directory outside Drive sync, never the repo or a system dir."""
    base = os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_DATA_HOME")
    if not base:
        base = os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "studio-skills")


def is_inside(path, parent):
    path = os.path.normcase(os.path.abspath(path))
    parent = os.path.normcase(os.path.abspath(parent))
    return path == parent or path.startswith(parent + os.sep)


def system_dirs():
    dirs = []
    for name in ("SystemRoot", "ProgramFiles", "ProgramFiles(x86)", "ProgramData", "WINDIR"):
        value = os.environ.get(name)
        if value:
            dirs.append(value)
    dirs.extend(["/etc", "/usr", "/bin", "/sbin", "/lib", "/opt", "/var", "/boot"])
    return dirs


def check_target(target):
    """Return an error string if the target is unsafe, else None."""
    if is_inside(target, REPO_ROOT):
        return "refusing to write inside the repo tree: %s" % target
    for sys_dir in system_dirs():
        if sys_dir and is_inside(target, sys_dir):
            return "refusing to write into a system directory: %s" % target
    return None


def sources():
    """Return [(topic, path)] for topics whose source file exists."""
    found = []
    for topic, filename in TOPICS:
        path = os.path.join(SOURCE_DIR, filename)
        if os.path.isfile(path):
            found.append((topic, path))
    return found


def verify():
    """Check every topic has exactly one source file. Exit non-zero if incomplete."""
    ok = True
    for topic, filename in TOPICS:
        path = os.path.join(SOURCE_DIR, filename)
        if os.path.isfile(path):
            print("OK      %-34s %s" % (topic, filename))
        else:
            print("MISSING %-34s %s" % (topic, filename))
            ok = False
    print()
    print("verify: %d/%d topics present" % (len(sources()), len(TOPICS)))
    return 0 if ok else 1


def install(target, dry_run, force):
    error = check_target(target)
    if error:
        print("error: %s" % error)
        print("pass --target to a directory outside the repo and system dirs.")
        return 2

    found = sources()
    if dry_run:
        print("target: %s" % target)
        print("dry-run: would copy %d of %d skills" % (len(found), len(TOPICS)))
        for _, path in found:
            print("  copy %s -> %s" % (os.path.basename(path), target))
        missing = [t for t, _ in TOPICS if not any(tt == t for tt, _ in found)]
        for topic in missing:
            print("  MISSING %s" % topic)
        return 0 if not missing else 1

    os.makedirs(target, exist_ok=True)
    copied = skipped = 0
    for _, path in found:
        dest = os.path.join(target, os.path.basename(path))
        if os.path.exists(dest) and not force:
            print("skip    %s (exists, use --force)" % os.path.basename(path))
            skipped += 1
            continue
        shutil.copy2(path, dest)
        print("copied  %s" % os.path.basename(path))
        copied += 1
    print()
    print("installed %d, skipped %d into %s" % (copied, skipped, target))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Install Studio skills to a target directory.")
    parser.add_argument("--dry-run", action="store_true", help="list what would be copied, change nothing")
    parser.add_argument("--verify", action="store_true", help="check all 16 topics have a source file")
    parser.add_argument("--target", default=None, help="target skills directory (outside the repo)")
    parser.add_argument("--force", action="store_true", help="overwrite existing files")
    args = parser.parse_args(argv)

    if args.verify:
        return verify()
    return install(args.target or default_target(), args.dry_run, args.force)


if __name__ == "__main__":
    sys.exit(main())
