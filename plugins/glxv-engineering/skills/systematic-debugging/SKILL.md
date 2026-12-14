---
name: systematic-debugging
description: Investigue falhas sem causa demonstrada, regressões, encerramentos inesperados, falhas de compilação ou testes intermitentes. Dispense a investigação extensa quando causa e correção já forem evidentes.
---

# Diagnóstico orientado por evidências

Capture o sintoma exato, a primeira falha relevante e o cenário mínimo. Registre versão, entrada, frequência e diferenças frente a um caso que funciona. Compare alterações recentes, configuração e dependências.

Siga o dado ou estado incorreto de volta à origem. Em cada fronteira, compare o que saiu de uma camada com o que chegou à próxima. Formule uma hipótese falsificável e mude uma variável. Se o resultado contrariar a previsão, revise a hipótese antes de editar mais código.

Crie um caso de regressão, corrija a origem e repita o cenário inicial e um controle vizinho. Após falhas sucessivas, especialmente três hipóteses rejeitadas, reavalie o modelo do sistema, o isolamento e o próprio teste. Se persistir incerteza, separe causa, mitigação e observação ainda necessária.

- Para [rastrear a origem e distribuir validações](references/origem.md), inclusive entre processos.
- Para [condições de corrida, esperas e testes que deixam resíduos](references/intermitencia.md), com exemplos e auxiliar de diagnóstico em Windows.
