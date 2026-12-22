#!/usr/bin/env bash
# Version history for every Claude Code memory folder on this machine, in one local git repo.
# It has no remote and must never get one: notes hold private facts.
#   history.sh save "message"       commit the notes as they are now
#   history.sh git <git args...>    run git on the history (log, diff, show, checkout <commit> -- <path>)
set -euo pipefail

home="$HOME/.claude/dream"
work="$HOME/.claude/projects"
g() { git --git-dir="$home/history.git" --work-tree="$work" "$@"; }

if [ ! -d "$home/history.git" ]; then
  mkdir -p "$home"
  chmod 700 "$home"
  git init -q --bare "$home/history.git"
  g config core.bare false
fi

cd "$work"
case "${1:-}" in
  save)
    if [ -n "$(g remote)" ]; then echo "history has a remote: remove it first" >&2; exit 1; fi
    # Name the memory folders: a plain "add -A" would walk gigabytes of transcripts.
    dirs=()
    for d in ./*/memory; do
      if [ -n "$(ls -A "$d" 2>/dev/null)" ] || [ -n "$(g ls-files -- "$d")" ]; then dirs+=("$d"); fi
    done
    [ "${#dirs[@]}" -gt 0 ] || { echo "no notes yet"; exit 0; }
    g add -A -- "${dirs[@]}"
    if g diff --cached --quiet; then echo "no changes"; else g commit -q -m "${2:-snapshot}" && g log -1 --format='saved %h %s'; fi
    ;;
  git) shift; g "$@" ;;
  *) sed -n '2,6p' "$0"; exit 1 ;;
esac
