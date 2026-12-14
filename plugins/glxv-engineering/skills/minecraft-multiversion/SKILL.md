---
name: minecraft-multiversion
description: "Investigate incompatibilities across Minecraft versions, mappings, mods, client or server bridges and loaders."
---

# Minecraft across versions

Identify the actual checkout and loaded artifact. Build only affected rows of Minecraft × loader/API × Java × mappings × side. Compare each bridge contract against its version lifecycle. Retain the working implementation as a control. Pin modpack hashes, settings and required dependencies.

Build the distributable, inspect resources, remapping and discovery, then exercise the target in an authorized test profile. Record startup logs, events and player or server observation. Limit a bridge-only result to its contract. Use mc-pilot for inspection when connected.

[Failures across versions](references/field.md)

**Example** — Isolate why the HUD works on Fabric but fails on the 1.16.1 LAN host.
