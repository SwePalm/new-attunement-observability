# Method v3.1: the grader must search every claim

Date: 2026-12-07
METHOD_VERSION before: 3.0. After: 3.1.
Status: PROPOSED as a pull request, for human merge.

## Evidence

First full cohort, run 2026-12-07-2 (rules-and-power, 83 claims graded,
12 resolved). In `alignment/grading.json`, 6 of 12 claims carry notes such
as "Not re-checked this run; resolve-by 2027-09 has not passed", for example
alignment-2026-07-03, alignment-2026-08-03, alignment-2026-09-01 and
alignment-2026-09-03. The grader read 31,000 tokens for that theme, against
87,000 to 278,000 for the other five. The identity trial (2026-12-08) showed
the same low figure, 28,000.

Cause: `prompts/grade.md` allowed skipping a claim that "waits on a dated
event that is still in the future". The grader stretched this to any claim
whose resolve-by month had not passed, and repeated the previous grade note
instead of searching.

## Change

`prompts/grade.md`, the last research bullet:

Before: "Spend effort where a claim could have moved since its last grade.
If a claim waits on a dated event that is still in the future, say so in one
line and move on."

After: "Search for every claim. The one exception is a claim that waits on a
single event with a known date still in the future, such as a scheduled
ruling or publication: say so in one line and move on. A resolve-by month
that has not passed is not a reason to skip, because claims are often
confirmed or falsified early. The last grade note tells you what was true
then, not what is true now, so do not repeat it as a finding."

## Expected effect

No grade notes of the form "not re-checked this run". Grading cost per theme
rises, probably toward the upper end seen in this cohort ($0.25 to $0.40 a
theme). A later review can count "not re-checked" notes and compare tokens
read per claim.

## Drift risk

Higher cost, and more early confirmations found, so the confirmation rate is
not comparable with run 2026-12-07-2 for the six themes graded there.
