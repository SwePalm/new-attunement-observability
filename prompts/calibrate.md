Today: {date}

This observatory keeps a short memo of its own systematic mistakes: biases in how it writes and grades claims, each backed by graded claim ids. The memo is read by the step that writes new bets, so it is how the pipeline learns without anyone editing its prompts. It is deliberately small, at most {max_active} active heuristics, and every heuristic expires unless new grades support it.

Here is the current memo:

{memo}

Here is everything that was graded since the memo was last updated:

{grading}

Decide what the new grades mean for the memo. You can:

- reconfirm an active heuristic, when new grades show the same error again. Add a note naming the claim ids and what happened.
- add a heuristic, when at least two newly graded claims show a recurring error the memo does not cover. It must be a falsifiable statement about this pipeline's bias, not a comment about the world and not writing advice.
- retire a heuristic the new grades contradict, with the reason.
- put a pattern on the watch list when you see it but cannot yet cite two claims.

Doing nothing is a legitimate outcome and often the right one. A memo that grows every cycle stops being read.
