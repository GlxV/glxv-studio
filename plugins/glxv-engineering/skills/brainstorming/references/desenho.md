# How to review a proposal before implementation

Define the normal path and a counterexample that reveals a design choice. If the answer depends on the team, version, or environment, make that boundary explicit. Prefer the project's established approach when it meets the request. Avoid redesigning neighboring components for convenience.

## Example decision

Should an export queue survive a restart? An in-memory queue works for disposable previews and simplifies cancellation. Persisting the queue lets you recover long-running jobs but requires tracking source file versions and handling partial output. If continuity is required, recommend storing the input identifier, parameters, and last confirmed step. On reopening, validate the input before resuming. Test by stopping the process between writing and publishing the file. The previous output must remain intact.

## Writing a specification for someone else

When saving the specification, follow repository conventions. Record the goal, exclusions, chosen option, rejected alternative, and the assumption that would change the decision. For each component, identify who owns the state, the public contract, dependencies, failure modes, and observable recovery behavior. Identify consumers of changed contracts. Split larger projects into deliverables that can be demonstrated independently.

To review the specification, try walking through the implementation using only the text. Cite the section and consequence of each gap. Look for conflicting requirements, unmeasurable terms, functions with no consumers, and undefined error behavior. Tie each criterion to an observation. Escalate only ambiguities that could change the outcome. A separate plan adds value only when there are dependencies or execution risks.
