#!/usr/bin/env bash
# Links JStack skills into ~/.claude/skills. Pull the repo to update them.
#   ./install.sh                 every skill
#   ./install.sh gavel prs       only these
#   ./install.sh --remove        take the links out again
#   SKILLS_DIR=~/.agents/skills ./install.sh   for Codex and other agents that read that folder
# It only makes links. A skill you already have under the same name is left alone.
set -euo pipefail

repo="$(cd "$(dirname "$0")" && pwd -P)"
target="${SKILLS_DIR:-${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}}"

remove=0
names=()
for arg in "$@"; do
  case "$arg" in
    --remove) remove=1 ;;
    -*) echo "unknown option $arg, try --remove" >&2; exit 1 ;;
    *)
      if [ ! -f "$repo/skills/$arg/SKILL.md" ]; then echo "no skill called $arg, nothing changed" >&2; exit 1; fi
      names+=("$arg") ;;
  esac
done
if [ "${#names[@]}" -eq 0 ]; then
  for dir in "$repo"/skills/*/; do names+=("$(basename "$dir")"); done
fi

mkdir -p "$target"
for name in "${names[@]}"; do
  src="$repo/skills/$name"
  dest="$target/$name"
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
