# Where the data first diverged

Start with the exception closest to the original failure, following chained causes and logs preceding the final error. Note the invalid value, its producer, and the last correct value. Walk up the stack to the first incorrect transition. Across queues and processes, correlate the request, producer, consumer, version, and event order. Clocks on different machines may disagree.

## Configuration example

The build finds a library and the application fails to load it. Compare the resolved, packaged, and actually loaded artifacts by name, version, and hash. If the first two match, try starting the same copy with a controlled load path. Preserve the failing artifact before attempting a full rebuild. A secondary exception during cleanup can hide the first error.

## Example of a disk side effect

A test writes to the project root. Before the write, capture the stack, test identifier, and whether the destination was missing, empty, or relative. Record only necessary information and exclude secrets. Check whether an initializer read a fixture before it was assigned a temporary directory. An empty path resolved against the current directory looks valid after normalization.

Choose layers with distinct responsibilities.

1. Reject missing or empty input values before normalization.
2. During the operation, confirm the authorized destination by resolving the real path of the existing ancestor and inspecting links or junctions.
3. In the fixture, give each test a unique root. Confine side effects to the disposable copy.
4. Test the negative path, confirm that no writes occurred outside the root, and remove temporary instrumentation.

## If the failure does not recur

Record the total number of attempts, variations tried, and remaining plausible explanations. In an emergency, an authorized rollback can restore service without identifying the cause. Preserve evidence for the next occurrence. Retry only idempotent operations with a defined deadline and attempt limit. A timeout cannot tell you whether the other side has already applied a write.
