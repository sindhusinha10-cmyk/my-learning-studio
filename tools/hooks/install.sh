#!/bin/sh
# Install the polity pre-commit hook into this clone. Run from the repo root.
set -e
git rev-parse --git-dir >/dev/null 2>&1 || { echo "not a git repository"; exit 1; }
hooks="$(git rev-parse --git-dir)/hooks"
mkdir -p "$hooks"
cp tools/hooks/pre-commit "$hooks/pre-commit"
chmod +x "$hooks/pre-commit"
echo "installed $hooks/pre-commit"
