---
name: unreal-engine-modding
description: "Diagnose authorized local UE4 or UE5 mods involving UE4SS, Lua, Blueprints, assets or saves."
---

# Unreal Engine mods

Identify the engine version, game build, UE4SS version, mod order and deployment method. Preserve settings and saves. Check whether deployed files and staging are hardlinked before editing. Use an isolated copy and establish the last working scenario.

Correlate the crash log, Lua log and game event. Distinguish asset mounting failures, missing reflected symbols and stale references after map travel. Compare without the suspect mod, with it alone and with the necessary set. Restore test state. Limit conclusions if the original sequence cannot be reproduced.

[Isolating lifecycle crashes](references/field.md)

**Example** — Isolate a crash after respawn that occurs only with two Lua mods enabled.
