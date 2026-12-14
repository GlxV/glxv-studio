---
name: reasoning-budget
description: "Ajuste o uso de contexto em logs extensos, sessões caras ou decisões sobre esforço de raciocínio e delegação."
---

# Contexto e esforço

Comece pela pergunta que muda a próxima decisão. Em logs, obtenha volume, primeiro erro causal, cadeia de exceções e janela de eventos do mesmo processo. Preserve o original. Guarde localizadores (arquivo, linhas, hash, build) e releia só se o estado, ambiente ou hipótese mudar.

Estime dificuldade pela ambiguidade, irreversibilidade e custo de uma conclusão falsa. Recomende esforço baixo para transformação conhecida, médio para investigação delimitada e alto para interações difíceis de reproduzir, se a superfície oferecer esses níveis. Não mude modelo ou configuração. Mantenha a evidência que contradiz a hipótese mesmo sob pressão de contexto.

[Leitura seletiva e contabilidade](references/field.md)

**Exemplo** — Encontre a causa da falha neste log de 80 MB e indique quais trechos sustentam o diagnóstico.
