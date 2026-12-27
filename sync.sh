#!/usr/bin/env bash
# Synchronize already committed work only. Never stage project files or force push.
set -euo pipefail
cd "$(dirname "$0")"
die() { printf '%s\n' "$*" >&2; exit 1; }
[[ "$(git rev-parse --show-toplevel)" = "$(pwd -P)" ]] || die "Run the catalog copy of sync.sh."
for key in url pushurl; do
  url=$(git config --get-all "remote.origin.$key" || :)
  if [[ "$key" = pushurl && -z "$url" ]]; then continue; fi
  case "${url%.git}" in
    https://github.com/BIN0806/agent-skills|git@github.com:BIN0806/agent-skills|ssh://git@github.com/BIN0806/agent-skills) ;;
    *) die "Expected origin to be BIN0806/agent-skills." ;;
  esac
done
[[ "$(git symbolic-ref -q HEAD)" = refs/heads/main ]] || die "Switch to main before syncing."
state=$(git status --porcelain)
[[ -z "$state" ]] || die "Local changes found. Review and commit the intended catalog edits first."
git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main
local_commit=$(git rev-parse HEAD)
remote_commit=$(git rev-parse refs/remotes/origin/main)
if [[ "$local_commit" = "$remote_commit" ]]; then
  echo "Already synchronized."
elif git merge-base --is-ancestor "$local_commit" "$remote_commit"; then
  git merge --ff-only "$remote_commit"
elif git merge-base --is-ancestor "$remote_commit" "$local_commit"; then
  git push origin "$local_commit:refs/heads/main"
else
  die "Both sides changed. Review git log --left-right --oneline main...origin/main and reconcile before syncing."
fi
[[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ]] || die "Sync incomplete. Check git status."
