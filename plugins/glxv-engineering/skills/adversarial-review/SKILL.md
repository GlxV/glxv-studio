---
name: adversarial-review
description: "Procure regressões, falhas de concorrência, perdas de dados e falsos positivos em implementações ou testes com risco concreto."
---

# Revisão adversarial

Reconstrua o contrato pelo chamador e pelos dados persistidos. Tente refutá-lo com entrada no limite, cancelamento, intercalação de operações ou falha parcial plausível. Acompanhe a aquisição e liberação de recursos nas saídas excepcionais. Confira se permissões, logs e dados ficam limitados ao necessário.

Para cada achado informe impacto, precondição, caminho e linha, evidência reproduzível e como verificar a correção. Separe risco não reproduzido. Quando houver autorização e independência útil, entregue ao revisor contrato e diff sem sua conclusão. Reproduza antes de aceitar. Sem achados, explicite cobertura e risco residual.

[Matriz de falhas e eficácia dos testes](references/field.md)

**Exemplo** — Revise o exportador concorrente e demonstre se uma falha parcial pode substituir o último arquivo válido.
