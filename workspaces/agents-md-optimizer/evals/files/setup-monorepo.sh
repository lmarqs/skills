#!/bin/sh
# Copies the monorepo fixture to $1 and adds its two CLAUDE.md files there. The repository ignores CLAUDE.md, and one
# kept here would make Claude skip AGENTS.md in these directories.
set -eu
dest=$1
cp -a "$(dirname "$0")/monorepo" "$dest"
ln -s AGENTS.md "$dest/CLAUDE.md"
printf '@AGENTS.md\n' > "$dest/packages/api/CLAUDE.md"
