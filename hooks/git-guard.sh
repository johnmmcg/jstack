#!/bin/bash
# Claude Code PreToolUse hook: stops the git commands that lose work or push straight to main.
# Ordinary branch pushes go through. See README.md in this folder to turn it on.
#
# It reads the text of the command. It is a guard rail for an honest mistake, not a security
# boundary: a script or an alias can still run anything.
#
# Grew out of git-guardrails-claude-code in github.com/mattpocock/skills.
# Copyright (c) 2026 Matt Pocock, MIT. The notice is in THIRD_PARTY_NOTICES.md.

PROTECTED="main master" # branches nobody pushes to directly

command -v jq >/dev/null || { echo "git-guard needs jq, so it is checking nothing. Install jq." >&2; exit 1; }

INPUT=$(cat)
COMMAND=$(jq -r '.tool_input.command // empty' <<<"$INPUT")
CWD=$(jq -r '.cwd // empty' <<<"$INPUT")

# Join lines that end in a backslash, and drop quotes so "main" reads as main.
TEXT=${COMMAND//\\$'\n'/ }
TEXT=$(tr -d "\"'" <<<"$TEXT")

block() {
  echo "BLOCKED by git-guard: $1. If the user wants this, they can run it themselves." >&2
  exit 2
}

GIT='git([[:space:]]+(-[cC][[:space:]]+[^[:space:]]+|--[^[:space:]]+))*[[:space:]]+'
END='([[:space:];&|)]|$)'

matches() { grep -qE -- "$1" <<<"$TEXT"; }
matches "${GIT}reset[[:space:]]([^;&|]*[[:space:]])?--hard${END}" && block "git reset --hard throws away uncommitted work"
matches "${GIT}clean[[:space:]]([^;&|]*[[:space:]])?(-[a-zA-Z]*f|--force)" && block "git clean -f deletes untracked files for good"
matches "${GIT}branch[[:space:]]([^;&|]*[[:space:]])?-D${END}" && block "git branch -D deletes a branch that may not be merged"
matches "${GIT}(checkout|restore)[[:space:]]([^;&|]*[[:space:]])?\.${END}" && block "this throws away every uncommitted change in the folder"

is_protected() {
  local b
  for b in $PROTECTED; do [ "${1#refs/heads/}" = "$b" ] && return 0; done
  return 1
}

# The folder a push runs in: the session's folder, then each cd before the push, then git -C.
folder_for() {
  local dir="${CWD:-.}" to
  while IFS= read -r to; do
    to="${to/#\~/$HOME}"
    case "$to" in "") ;; /*) dir="$to" ;; *) dir="$dir/$to" ;; esac
  done < <(
    grep -oE "(^|[;&|(])[[:space:]]*cd[[:space:]]+[^;&|)]+" <<<"${TEXT%%"$1"*}" | sed -E 's/^[;&|(]?[[:space:]]*cd[[:space:]]+//; s/[[:space:]]+$//'
    sed -nE 's/^git.*[[:space:]]-C[[:space:]]+([^[:space:]]+).*$/\1/p' <<<"${1%%push*}"
  )
  echo "$dir"
}

check_push() {
  local push="$1" lease=0 tags=0 skip=0 a branch
  local rest="${push#*push}"
  local pos=()
  set -f
  for a in $rest; do
    if [ "$skip" -eq 1 ]; then skip=0; continue; fi
    case "$a" in
      --force | --force=* | --force-if-includes) block "a force push can erase someone's commits. Use --force-with-lease with a named remote and branch" ;;
      --force-with-lease*) lease=1 ;;
      --mirror | --all | --branches) block "git push $a pushes every branch, main included" ;;
      --tags) tags=1 ;;
      -o | --push-option | --receive-pack | --exec | --repo) skip=1 ;;
      --*) ;;
      *'>' | *'<') skip=1 ;;
      *'>'* | *'<'*) ;;
      -*f*) block "a force push can erase someone's commits. Use --force-with-lease with a named remote and branch" ;;
      -*) ;;
      +*) block "a + in front of a branch is a force push" ;;
      *) pos+=("$a") ;;
    esac
  done
  set +f

  if [ "$lease" -eq 1 ] && [ "${#pos[@]}" -ne 2 ]; then
    block "--force-with-lease needs exactly one remote and one branch: git push --force-with-lease origin my-branch"
  fi
  if [ "${#pos[@]}" -lt 2 ]; then
    [ "$tags" -eq 1 ] && return
    pos=(origin HEAD)
    [ "$lease" -eq 1 ] && block "--force-with-lease needs a named branch"
  fi

  for a in "${pos[@]:1}"; do
    a="${a##*:}"
    is_protected "$a" && block "this pushes straight to ${a#refs/heads/}. Push a branch and open a PR"
    case "$a" in
      HEAD | @ | *'$'*)
        [ "$lease" -eq 1 ] && block "--force-with-lease needs the branch written out, not $a"
        branch=$(git -C "$(folder_for "$push")" rev-parse --abbrev-ref HEAD 2>/dev/null)
        is_protected "$branch" && block "the current branch is $branch, so this pushes straight to it. Push a branch and open a PR"
        ;;
    esac
  done
}

while IFS= read -r push; do
  [ -n "$push" ] && check_push "$push"
done < <(grep -oE -- "${GIT}push([[:space:]][^;&|()]*|$|[;&|)])" <<<"$TEXT" | sed -E 's/[;&|)]+$//')

exit 0
