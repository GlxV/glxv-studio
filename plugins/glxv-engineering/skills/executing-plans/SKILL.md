---
name: executing-plans
description: Execute ou retome diretamente um plano existente com verificações por etapa, especialmente quando tarefas dependem entre si. Para criar o plano, use outra abordagem.
---

# Execução direta de um plano

Leia o plano completo e a especificação referida. Confronte-os com o pedido atual, o checkout, as mudanças locais e os pré-requisitos reais. Confirme evidências anteriores antes de pular tarefas. Preserve mudanças concorrentes.

Execute em lotes coerentes, respeitando dependências. Marque cada lote como em andamento, verificado ou bloqueado. Ao fim de cada lote, rode a verificação prevista e compare com o resultado esperado. Adapte passos obsoletos com justificativa.

Se uma verificação falhar, isole a causa e suspenda só as etapas afetadas. Continue o trabalho independente. Reavalie o plano quando a premissa mudar. Não repita a mesma tentativa sem nova informação.

Confira a integração final e indique o que falta. Ações Git seguem a autorização vigente. Veja [retomada e falhas de execução](references/retomada.md) para planos desatualizados ou interrompidos.
