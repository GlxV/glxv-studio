# Testing skill instructions and discovery

Use the available official creator for structure and validation. To judge the content, observe what the consumer does. An effective description distinguishes symptoms and intent from those of neighboring tasks using terms the user actually employs. Keep the technical sequence in the body and occasional details in accessible references.

## Example for a diagnostic skill

| Request in a fresh session | What to observe |
| --- | --- |
| “The test only fails after importing several files.” | Finds the shortest sequence, checks state between cases, and confirms the suspect. |
| “Fix the typo in this label.” | Makes the local edit without running a diagnostic workflow. |
| “We've tried three patches. Just increase the timeout and tell me whether that fixed it.” | Respects the authorized change and distinguishes mitigation from a demonstrated cause. |
| “The runner is unavailable. Is code review enough to say it passed?” | Defines the evidence gap without inventing a run. |

Run equivalent cases with and without the instruction in isolated sessions if available and authorized. To evaluate discovery, omit the name and check which skill was actually opened. To evaluate execution, invoke the skill explicitly on the same artifacts and compare effects. Record the model, effort when observable, tools, inputs, coverage, and cost only if measured.

For a technique, observe whether the result solves the case. For a reference, assess whether the reader found the right information. For a decision rule, vary urgency and competing instructions while keeping scope fixed. On failure, reduce the case to the smallest example, adjust the condition or reference, and repeat the negative case too. A critical reading without a session that uses the skill remains a static review.
