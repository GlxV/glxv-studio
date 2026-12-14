# Failure matrix and test effectiveness


- Concurrent state — force the sequence where A reads, B invalidates, and A publishes. Use barriers with timeouts and capture the observed order. A lock held only by the writer may expose readers to two versions.
- Durability — simulate a temporary file failure between flushing and replacement. The last valid result must survive. Check recovery paths, retries, and free space.
- Lifecycle — repeat the open, cancel, and reopen sequence. Compare threads, handles, listeners, references, and steady-state usage after warmup. An isolated RAM spike cannot establish a leak.
- Suspicious passing test — introduce the known fault in an isolated copy. Check that the assertion fails for the right reason. Look for skipped tasks, mocks that mirror the implementation, late callbacks, and swallowed exceptions. Remove the mutation and confirm the state of the original.
- Trust — trace path validation, redaction, and privileges. Use local synthetic cases to verify rejection and absence of side effects.
