---
name: finishing-a-development-branch
description: Avalie como integrar ou preservar uma branch ao concluir uma implementação. Se o usuário já escolheu a operação Git, siga essa decisão sem novo menu.
---

# Encerrar trabalho em uma branch

Confira a base pretendida, o estado do checkout, a origem do worktree e a revisão testada. Verifique também arquivos novos, ignorados importantes e mudanças sem commit que uma integração deixaria de fora.

Se faltar decisão, explique as opções relevantes de integração local, publicação com PR ou preservação. Mantenha o trabalho até haver autorização para a ação correspondente. Trate descarte apenas sob pedido explícito com perdas identificadas.

Teste o resultado integrado antes de declarar sucesso. Em caso de conflito, rejeição do push ou falha de teste, preserve os estados recuperáveis e investigue. Mantenha o worktree para revisão de PR. Limpeza só no alvo comprovado, autorizado e seguro.

Para HEAD destacado, divergências e remoção, veja [fechamento seguro](references/integracao.md).
