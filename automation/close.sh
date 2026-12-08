#!/usr/bin/env bash
# Close the cycle, start to pull request.
#
#   ./automation/close.sh
#   ./automation/close.sh --partial     (not all 22 themes have a scenario yet)
#   ./automation/close.sh --budget 25   (continue a close that hit its cap)
#
# Run it after the fourth weekly run of a cycle has been merged. It writes
# the calibration update, delta report, frameworks, meta-analysis and
# outlook on a branch of their own, then commits, pushes and opens a pull
# request. If a close ran out of budget, start the script again with a
# higher --budget and it continues on the same branch.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -n "$(git status --porcelain)" ]; then
  echo "You have uncommitted changes. Commit or stash them first."; exit 1
fi

git fetch --quiet origin
UNMERGED=$(git branch -r --no-merged origin/main | sed 's#^ *origin/##')

# A weekly run that is not merged yet would be missing from the close.
for B in $(echo "$UNMERGED" | grep -E '^observatory-[0-9][0-9-]*$' || true); do
  if git cat-file -e "origin/$B:output/${B#observatory-}/run.json" 2>/dev/null; then
    echo "The run on branch $B is not merged yet."
    echo "Merge its pull request on github.com, then start this script again."
    exit 0
  fi
done

OPEN=$(echo "$UNMERGED" | grep -E '^cycle-[0-9]{4}-[0-9]{2}-[0-9]{2}$' | head -1 || true)
if [ -n "$OPEN" ]; then
  git checkout --quiet "$OPEN"
  git pull --quiet --ff-only || true
  STATUS=$(python -c "import json;print(json.load(open('output/$OPEN/cycle.json'))['status'])")
  if [ "$STATUS" != "paused" ]; then
    echo "The close on branch $OPEN is finished and waiting for you."
    echo "Merge its pull request on github.com."
    exit 0
  fi
  echo "Continuing the paused close on branch $OPEN."
  BRANCH="$OPEN"
else
  git checkout --quiet main
  git pull --quiet --ff-only
  BRANCH="cycle-$(date +%F)"
  git checkout --quiet -B "$BRANCH"
fi

python -m observatory close "$@"

STATUS=$(python -c "import json;print(json.load(open('output/$BRANCH/cycle.json'))['status'])")
git add ledger output
git commit --quiet -m "Cycle close ${BRANCH#cycle-} ($STATUS)" || echo "Nothing new to commit."
git push --quiet -u origin "$BRANCH"

if command -v gh >/dev/null; then
  gh pr view "$BRANCH" >/dev/null 2>&1 || \
    gh pr create --title "Cycle close ${BRANCH#cycle-}" \
                 --body "Calibration, delta report, frameworks, meta-analysis and outlook. Start with output/$BRANCH/outlook.md." || \
    echo "Could not open the pull request automatically. Open it on github.com."
else
  echo "Branch $BRANCH is pushed. Open the pull request on github.com."
fi
if [ "$STATUS" = "paused" ]; then
  echo "Close ${BRANCH#cycle-} is paused on its budget. Continue with: ./automation/close.sh --budget 25"
else
  echo "Close ${BRANCH#cycle-} is $STATUS. Read output/$BRANCH/outlook.md first."
fi
