# Making a test catch a real defect

## Boundary contract

Consider a hypothetical limit of three attempts in total. Use a local operation with programmed responses and a controlled clock. Record the inputs received and actual effects on the caller.

| Operation responses | Expected observation | Mutation detected |
| --- | --- | --- |
| success A | A and one call | retry after success |
| transient failure, success B | B and two calls | giving up too soon |
| three transient failures, success C | error after the third, C untouched | one extra attempt |
| permanent failure, success D | original failure and one call | misclassification |

The call count matters here because it is part of the public limit. Derive the table values from the requirement. If the test reads the production constant itself to build the expectation, it may accept an incorrect limit. For non-idempotent operations, also test that a lost response causes no duplicate effect.

## Where to substitute a dependency

- Before using a mock, list the changes the real operation makes. If the next call reads a file written by the first, keep the write in a temporary directory and simulate only the external service.
- Provide distinct fixtures for success, errors, and malformed data. Check fields consumed downstream, units, optionality, and ordering specified by the contract. Check the substitute's fidelity against a known sample.
- Verify the result at the consumer. For integration, check arguments and order when something depends on them. The presence of a test double only confirms test setup.
- Keep fixture cleanup in test utilities. If setting up mocks is more complex than running the component, try local integration with disposable resources.

## Existing code and scripts

Compare the same test on the previous and candidate versions in authorized copies. If that is impractical, apply a reversible mutation only to a copy of your own and describe how this experiment differs from reproducing the historical regression. For a CLI, check output, exit code, and files written and preserved. Exercise invalid input and a path containing spaces on Windows. For a UI, observe what the user sees after an error.
