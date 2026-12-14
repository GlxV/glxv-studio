---
name: minecraft-multiversion
description: "Investigue incompatibilidades entre versões, loaders, mods, mappings e bridges de cliente ou servidor Minecraft."
---

# Minecraft multiversão

Identifique o checkout e artefato efetivamente carregado. Monte só as linhas afetadas de uma matriz Minecraft × loader/API × Java × mappings × lado. Compare o contrato da bridge com o ciclo de vida de cada versão. Preserve a implementação que funciona como controle. Em modpack, fixe hashes, configurações e dependências obrigatórias antes de isolar conflitos.

Compile o artefato distribuível, confira recursos, remapeamento e descoberta do mod. Execute a versão afetada em perfil de teste autorizado. Registre launch log, eventos e observação do jogador ou servidor. Se só houver teste da bridge, limite a conclusão ao contrato. Use mc-pilot para inspeção quando conectado.

[Falhas que mudam de uma versão para outra](references/field.md)

**Exemplo** — Isole por que o mesmo HUD aparece no cliente Fabric e falha no host LAN da bridge 1.16.1.
