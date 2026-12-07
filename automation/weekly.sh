#!/usr/bin/env bash
# One weekly run, start to pull request.
#
#   ./automation/weekly.sh
#   ./automation/weekly.sh --budget 40     (continue a run that hit its cap)
#
# Does the git steps for you. It finds out where things stand and then
# either continues a paused run on its branch, or starts a new run on a new
# branch from an up-to-date main. Afterwards it commits, pushes and opens a
# pull request (that last step needs the GitHub CLI, gh).
#
# It refuses to start a new run while an earlier run's pull request is still
# unmerged. The ledger is append-only, and two unmerged runs would each
# append to their own copy of it.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -n "$(git status --porcelain)" ]; then
  echo "You have uncommitted changes. Commit or stash them first."; exit 1
fi

git fetch --quiet origin
# An open run is an unmerged observatory-<folder> branch that holds a v3 run
# file. Older branches from method v2 have no run.json and are ignored.
OPEN=""
for B in $(git branch -r --no-merged origin/main | grep -o 'observatory-[0-9][0-9-]*' || true); do
  if git cat-file -e "origin/$B:output/${B#observatory-}/run.json" 2>/dev/null; then
    OPEN="$B"; break
  fi
done

if [ -n "$OPEN" ]; then
  git checkout --quiet "$OPEN"
  git pull --quiet --ff-only || true
  read -r RUN_DATE KIND <<<"$(python -m observatory next)"
  if [ "$KIND" != "continue" ]; then
    echo "The run on branch $OPEN is finished and waiting for you."
    echo "Merge its pull request on github.com, then start this script again."
    exit 0
  fi
  echo "Continuing the paused run $RUN_DATE on branch $OPEN."
  BRANCH="$OPEN"
else
  git checkout --quiet main
  git pull --quiet --ff-only
  read -r RUN_DATE KIND <<<"$(python -m observatory next)"
  if [ "$KIND" = "done" ]; then
    echo "Today's run ($RUN_DATE) is already done and merged. Nothing to do."; exit 0
  fi
  BRANCH="observatory-$RUN_DATE"
  git checkout --quiet -B "$BRANCH"
fi

python -m observatory run "$@"

STATUS=$(python -c "import json;print(json.load(open('output/$RUN_DATE/run.json'))['status'])")
git add ledger output
git commit --quiet -m "Run $RUN_DATE ($STATUS)" || echo "Nothing new to commit."
git push --quiet -u origin "$BRANCH"

if command -v gh >/dev/null; then
  gh pr view "$BRANCH" >/dev/null 2>&1 || \
    gh pr create --title "Observatory run $RUN_DATE" --body-file "output/$RUN_DATE/RUN.md" || \
    echo "Could not open the pull request automatically. Open it on github.com."
else
  echo "Branch $BRANCH is pushed. Open the pull request on github.com."
fi
echo "Run $RUN_DATE is $STATUS."
if [ "$STATUS" = "paused" ]; then
  echo "See output/$RUN_DATE/RUN.md for why, then start this script again to continue it."
fi
