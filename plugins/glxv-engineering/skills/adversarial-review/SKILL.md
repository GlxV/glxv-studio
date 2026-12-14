---
name: adversarial-review
description: "Procure regressões, concorrência, perdas de dados e falsos positivos em implementações ou testes com risco concreto."
---

# Revisão adversarial

Reconstrua o contrato pelo chamador e pelos dados persistidos. Tente refutá-lo com entrada de limite, cancelamento, interleaving ou falha parcial plausível. Siga aquisição e liberação de recursos nas saídas excepcionais. Confira se permissões, logs e dados ficam limitados ao necessário.

Para cada achado informe impacto, precondição, caminho e linha, evidência reproduzível e como verificar a correção. Separe risco não reproduzido. Quando houver autorização e independência útil, entregue ao revisor contrato e diff sem sua conclusão. Reproduza antes de aceitar. Sem achados, explicite cobertura e risco residual.

[Matriz de falhas e eficácia dos testes](references/field.md)

**Exemplo** — Revise o exportador concorrente e demonstre se uma falha parcial pode substituir o último arquivo válido.
