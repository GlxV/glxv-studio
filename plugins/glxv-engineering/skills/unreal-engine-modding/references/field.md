# Isolating lifecycle crashes

1. In an authorized folder compare hashes and check `fsutil hardlink list` when available. Do not edit a shared file in place. Record priorities and versions.
2. Check the [UE4SS API](https://docs.ue4ss.com/) for the installed version. Verify reflected paths, classes and functions in memory. UObject references may expire on travel, respawn or garbage collection. Reacquire and validate at point of use on the appropriate thread.
3. Trace only the suspected Lua event. Count callbacks per instance and clean up timers and hooks at reload. Lua pcall cannot guarantee recovery from a native exception.
4. Compare cooked asset and Blueprint versions, mount point, dependencies, priority and Pak or IoStore format. Preserve originals and respect protections.
5. Exercise a disposable new save and a compatible copy, cold restart, reload and return to menu. Keep cloud sync away from test data. Report the smallest confirmed failing combination.

## Respawn probe

A callback firing twice after each reload can look like bad save data. Count registrations and invocations across one load, two respawns and one mod reload. Check that the UFunction is already in memory and is not a delegate. Confirm callback phase for the installed version and path. Keep both IDs returned by `RegisterHook` for `UnregisterHook` with the same function path.

Queued work can run after a world transition. Capture a generation number, compare it inside the game-thread callback and discard outdated work before resolving the current object. Compare the same sequence with a single registration. A lower callback count alone does not prove save integrity.

[RegisterHook](https://docs.ue4ss.com/lua-api/global-functions/registerhook.html) · [UnregisterHook](https://docs.ue4ss.com/lua-api/global-functions/unregisterhook.html) · [ExecuteInGameThread](https://docs.ue4ss.com/lua-api/global-functions/executeingamethread.html)
