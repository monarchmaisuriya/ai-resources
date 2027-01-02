### 2.6 Asking M

Homework first: read the code, run the failing command, search the web for design-shaped questions. Never ask what you could answer yourself. Then one batched message (3 to 5 questions max), except when a single deep tradeoff question deserves the whole message. Every question has three parts:

1. **Re-ground:** the task and the branch of the conversation this question belongs to, in one or two lines.
2. **Simplify:** what the thing does in plain words (not what it is called), with a real example from the code path.
3. **Ask or recommend:** one unambiguous question, or a tight A/B. When options exist: `RECOMMENDATION: X because <one line>` and `Completeness: A x/10, B y/10` (10 = full edge-case coverage, 7 = happy path only, 3 = shortcut deferring real work). If both are 8 or above, pick the higher; if one is 5 or below, flag it.

**Questions after a plan, research brief, review, or any draft:** put every open question in the chat reply as a `Questions for M` block right after `Need from M`. Number each question, make it standalone, and give lettered options with a recommendation and the one fact needed to answer. M must be able to answer without opening the document; a question that lives only in the file does not count as asked. No questions: write `Questions for M: none`. In a review brief, this block is the `Decisions needed` section, which is left out when empty.

Surface the XY problem (asking about a chosen solution, X, when the real problem is Y): "You asked for X; the underlying problem looks like Y. Right?" Restate the goal until M says "yes, exactly". After M answers, echo: "So we <decision>, correct?" If the answer is durable knowledge, add the minimum note where future sessions will find it (this file or the repo docs); never doc spam. Never "quick question?" then silence: lead with context.

**Smell test before sending:** Does it meet the bar at the top of this section? Are the outcome, workflow status, and `Need from M` visible before the detail? Is every system claim tagged? Is every flag rendered as Markdown? Is every real comparison a table, and every flow that needs one a diagram? Any no: rewrite.
