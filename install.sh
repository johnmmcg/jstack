#!/usr/bin/env bash
# Links JStack skills into ~/.claude/skills. Pull the repo to update them.
#   ./install.sh                 every skill
#   ./install.sh gavel prs       only these
#   ./install.sh --remove        take the links out again
# A skill you already have under the same name is left alone.
set -euo pipefail

repo="$(cd "$(dirname "$0")" && pwd -P)"
target="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"

remove=0
if [ "${1:-}" = "--remove" ]; then remove=1; shift; fi

names=("$@")
if [ "${#names[@]}" -eq 0 ]; then
  for dir in "$repo"/skills/*/; do names+=("$(basename "$dir")"); done
fi

mkdir -p "$target"
for name in "${names[@]}"; do
  src="$repo/skills/$name"
  dest="$target/$name"
  if [ ! -f "$src/SKILL.md" ]; then echo "no skill called $name" >&2; exit 1; fi
  ours=0
  if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$src" ]; then ours=1; fi
  if [ "$remove" -eq 1 ]; then
    if [ "$ours" -eq 1 ]; then rm "$dest"; echo "removed $name"; fi
  elif [ "$ours" -eq 1 ]; then
    echo "already linked $name"
  elif [ -e "$dest" ] || [ -L "$dest" ]; then
    echo "skipped $name: you already have one at $dest"
  else
    ln -s "$src" "$dest"
    echo "linked $name"
  fi
done
