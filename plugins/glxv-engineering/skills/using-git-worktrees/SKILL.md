---
name: using-git-worktrees
description: Crie ou reutilize um worktree Git para isolar branches, preservar alterações locais ou testar em paralelo quando o isolamento for pedido ou útil. Dispense em edições pequenas sem conflito.
---

# Isolar um checkout

Confirme raiz, repositório dono, branch ou HEAD destacado, estado local e worktrees registrados. Distinga submódulo de checkout vinculado. Reutilize o isolamento existente se atender à tarefa.

Respeite o local e o vínculo com a sessão exigidos pelo ambiente. Na ausência de regra, considere a convenção do projeto. Em destino interno, confirme que o caminho exato é ignorado. Valide base, nome livre e destino novo antes da criação. Nunca force reutilização nem mude a branch de outro checkout.

Confirme caminho, HEAD e registro final. Prepare só o necessário após revisar scripts e dependências. Estabeleça uma linha de base e separe falhas preexistentes. Se a criação ou o vínculo falhar, inspecione o estado parcial antes de repetir.

Veja [comandos e exceções no Windows](references/isolamento.md), inclusive para submódulos e diretórios com espaços.
