# Triaging comments while tracking dependencies

Identify the original revision and the equivalent section in the current state. Classify the item as still applicable, already resolved, divergent, or inconclusive. A changed line may have moved the same defect into another function. Run a test or trace the entire path to the observable effect.

## Three decisions

**Compatibility.** The reviewer suggests replacing an old function with an API exclusive to JDK 21. The application still ships builds for Java 17. Check actual compiler and runtime targets, including variants. Preserve the Java 17 contract and evaluate a fix using an API available in both versions. If you only checked compilation for 17, report that runtime verification is pending.

**Scope.** A suggestion calls for persistence for an endpoint with no callers in the repository. Look for dynamic uses, plugins, documentation, and external clients before concluding that you can remove it. Product decisions and scope expansion belong to the user. Fix the demonstrated defect within the current contract if possible.

**Conflict.** One comment asks to remove validation from the reader, another recommends displaying the specific error in the menu. Find where the error originates and who consumes it. If the legacy variant still calls the reader directly, keeping validation at the source may meet both needs. Exercise both consumers before closing the items.

## Response

“I had only considered the new menu. The legacy variant also reads this file and reproduced the failure. I kept validation in the reader and added the regression case.” Report only what you observed. If authorized to reply on the platform, keep the response with the original comment and identify the tested revision. Avoid closing unresolved discussions or promising unverified results.
