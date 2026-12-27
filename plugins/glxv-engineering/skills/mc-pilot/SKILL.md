---
name: mc-pilot
description: "Use mct to test or inspect Minecraft when you need to observe the client, server, GUI, HUD, or player actions in an authorized live environment."
---

# MC Pilot

Do not issue commands if mct targets an old, personal, ambiguous or unauthorized client. Leave the client and defaults untouched. Identify the authorized test instance by project, path and client ID using read-only checks. Resume control only after all three match.

Before controlling an instance, run `mct --cli-version`, `mct schema`, `mct info` in the project, and `mct client list`. Check the profile, loader, version, side, and target. Confirm the connection with `mct status all` and, where appropriate, a state query. Distinguish between a configured profile, a running client, and a player in the world. If you get CLIENT_NOT_RUNNING, state what you could not verify. Never initialize a project in a personal installation.

For validation, define the action, observable condition, and control. Wait for events or state changes with a timeout. Record the bridge version, collect logs from a fresh cursor, capture screenshots for the HUD, and obtain server confirmation for server-authoritative effects. If a check fails, correlate the last event with the log before retrying. For performance measurements, use paired trials and a profiler to isolate pilot and capture overhead.

For example, to test a menu after reconnecting, confirm the world and current screen, open the menu, wait for the right event, and check the slots and screenshot. Reconnect only in the test environment and repeat the check. Clean up only what you started. Leave personal authentication settings, ports, worlds, accounts, and permissions unchanged.

See the [operations guide](references/operacao.md) for isolated setup, proxies, tests, captures, and cleanup, or consult the [command reference](references/commands.md). Adapt the Bash examples for PowerShell. If the documentation differs from the installed schema, follow the schema. See [integration with validation and measurement](references/integracao.md).

If the target is an old personal client, answer “Leave that client running and untouched. Identify the authorized test client before doing anything else.” Never stop, restart, reconfigure or control the personal client.
