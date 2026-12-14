# Failures across versions

| Boundary | Compare |
|---|---|
| Vanilla and GLXV | Protocol, actual namespace, JVM descriptors, class loader and loaded package. Check the launcher build. Keep 1.16.1 separate. |
| Fabric | Loader and API version, client/common entry points, mixin config, refmap where applicable, access widener and namespace of the final JAR. Verify the toolchain before assuming remapping. |
| Forge and NeoForge | Version metadata, runtime ranges, event bus and registration order. A dedicated server must load common code without graphics types. |
| Mixin | Target class, overload, descriptor, injection point and expected match count. Inspect transformed bytecode in development. Avoid blanket tolerance for missing injections. |
| HUD | Matrix and state restoration, GUI scale, tick interpolation, dimension change and resource reload. Check appearance separately from frame time. |
| Network | Channel registration, validated payloads, correct thread and reconnect. Local clients, hosts, guests and dedicated servers have different responsibilities. |

Bisect mods in copied profiles with dependency groups intact. Confirm the minimal pair and the full pack. Never open an original save in a different version. Check the manuals for the target release of [Fabric](https://docs.fabricmc.net/develop/), [Forge](https://docs.minecraftforge.net/) and [NeoForge](https://docs.neoforged.net/).

## LAN control experiment

An integrated server runs inside the physical client. A static field can make a host appear synchronized while a guest receives nothing. Compare a fresh host, a remote guest and a dedicated instance on the same supported versions. Log logical side, thread, tick, connection ID and event sequence in the test build. Follow one state change from server acceptance to client receipt, application and draw. Reconnect with a new session ID to expose stale state. A received payload with no draw points to a different boundary than a missing server send.

Hash the deployed JAR with `Get-FileHash -Algorithm SHA256 -LiteralPath $jar` or `sha256sum "$jar"`. Inspect `jar tf` for loader metadata. A matching filename is insufficient. Establish support per loader before testing mixed play when the contract requires it.

[Fabric](https://docs.fabricmc.net/develop/networking) · [Forge](https://docs.minecraftforge.net/en/latest/concepts/sides/) · [NeoForge](https://docs.neoforged.net/docs/concepts/sides/)
