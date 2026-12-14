---
name: benchmark-methodology
description: Planejar, executar ou interpretar benchmarks reproduzíveis, comparações A/B, regressões, percentis de latência, tempo por quadro e 1% lows. Use quando a pergunta for quanto mudou ou quão confiável é a medição. Para localizar a causa em um rastro use performance-profiling.
---

# Benchmarks reproduzíveis

Defina a decisão, a unidade independente e a diferença relevante antes de olhar os números. Preserve uma saída funcional verificável e a mesma quantidade de trabalho. Mantenha resultados brutos por execução e registre versões, máquina, configuração, ordem e fatores sem controle.

- Para escolher repetições, aquecimento, pareamento ou JMH, consulte [desenho experimental](references/design.md).
- Para resumir CSV por lote ou intervalos de frames, consulte [métricas e formato](references/metrics.md). Com Python 3.10+, rode `python -B scripts/measurements.py bench.csv` ou `python -B scripts/measurements.py frames.csv --frames-ms MsBetweenPresents`.

Compare dispersão entre execuções, tendência no tempo e caudas. Preserve os valores atípicos e só apresente uma análise filtrada se indicar o critério, os descartes e o resultado integral. Se faltou controle ou repetição, informe a observação e a incerteza. Uma única variante estabelece uma referência local.

**Exemplo** · “O patch melhorou o 1% low?” Reproduza a mesma rota, alterne as versões, confirme qual intervalo o CSV mede e compare pares de execuções. Se a coleta misturou menus e jogo em proporções diferentes, refaça a janela antes de atribuir a mudança ao patch.
