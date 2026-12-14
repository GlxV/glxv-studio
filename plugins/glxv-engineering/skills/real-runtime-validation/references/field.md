# Platform-specific evidence and negative controls


| Question | Execution and evidence | False positive to rule out |
|---|---|---|
| Does the HUD appear on the host? | In an authorized, connected client, check the mct schema, confirm the world, screen, host, and version, and capture before and after states and the server event if applicable | Wrong client or version, disabled overlay |
| Does the button save changes? | Use Playwright in the test project or Computer Use in the correct window. Click, reopen, and verify persisted state and layout at actual scale | Optimistic success toast despite a rejected write |
| Does the installer work? | Run the final package outside the build directory with a temporary profile. Compare the version, DLLs, logs, and second launch | Dependency supplied by the IDE |
| Is the video intact? | Use FFprobe, decode to EOF, sample before and after each cut, and check audio and clocks | Plausible duration and correct first frame despite a truncated ending |

Use automation tools exposed by the session and authorized by the user. Never reuse cookies or modify personal worlds. Store the smallest useful evidence locally with private data redacted. If the defect depends on timing, save the interval and sampling frequency.
