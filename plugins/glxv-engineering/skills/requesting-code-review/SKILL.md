---
name: requesting-code-review
description: Prepare uma revisão de mudanças relevantes antes de integrar, após uma correção sensível ou ao pedir uma segunda leitura do diff. Dispense em alterações mecânicas de baixo risco.
---

# Pedir uma revisão focada

Delimite a revisão pelo pedido, critérios de aceitação, arquivos e versões reais. Inclua as decisões que afetam compatibilidade e os testes realizados. Separe alterações locais das já registradas. O último commit pode representar apenas parte da entrega.

Use uma leitura independente quando autorizada, disponível e proporcional ao risco. Caso contrário, faça a revisão local e identifique-a como tal. Dê contexto suficiente para avaliar o resultado sem induzir o veredito. Peça somente leitura e achados demonstráveis.

Confira requisito por requisito, depois regressões, efeitos nos consumidores e lacunas dos testes. Confirme achados graves antes de avançar. Após ajustes, revise a diferença desde a leitura anterior e revalide a integração afetada.

Use o [modelo de pedido e seleção do diff](references/revisor.md) para múltiplos commits, trabalho parcial ou riscos de compatibilidade.
