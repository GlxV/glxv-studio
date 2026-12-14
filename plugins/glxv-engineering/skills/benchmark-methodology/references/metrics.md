# Contrato de medição

O [script de resumo](../scripts/measurements.py) lê CSV UTF-8, vírgula como separador, ponto decimal e cabeçalho único. Produz JSON ou retorna o código 2 se os dados forem inválidos. Use uma variante por arquivo. Compare os resultados por execução quando as amostras tiverem dependência temporal.

## Lotes

```csv
run,phase,iteration,elapsed_ns,operations
a,warmup,0,9999,10
a,measure,1,10,10
a,measure,2,30,10
b,measure,0,90,10
```

`iteration` deve ser único em cada execução, inclusive no aquecimento. O programa recusa duplicatas, fases desconhecidas, aquecimento após a medição, execução sem medições, valores não finitos ou não positivos de tempo e lotes de tamanhos diferentes. Cada amostra é `elapsed_ns / operations`. As linhas `warmup` ficam fora da medição.

- `batch_averages_ns_per_op` resume todas as médias de lote. A mediana do exemplo é 3 ns/op.
- `run_medians_ns_per_op` dá 2 e 9. `median_of_medians` dá 5,5 ns/op porque cada execução recebe o mesmo peso. `balanced=false` indica quantidades diferentes de lotes. Analise o motivo antes de combinar.
- MAD é a mediana dos desvios absolutos da mediana, sem fator de escala. Média, mediana e máximo respondem a perguntas diferentes. P95 e p99 usam posto `ceil(p × n)`, contado a partir de 1. Em amostras pequenas podem coincidir com o máximo.

## Frames

Use `--frames-ms NOME` apenas para intervalos positivos em milissegundos de uma captura homogênea, ordenada e já delimitada. O script não separa processos, swap chains, janelas ou tipos de frame. Confirme o significado da [coluna de origem](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md). Registre frames perdidos ou ausentes separadamente.

`fps` é `1000 / média dos intervalos`. Nesta ferramenta, `slowest_1pct_fps` é `1000 / média dos ceil(n/100) maiores intervalos`. Abaixo de 100 intervalos retorna `null`. Mesmo com 100, uma única amostra domina essa cauda. Informe a convenção utilizada pela fonte antes de comparar.

**Teste conhecido** · Em 99 intervalos de 10 ms e um de 40 ms, a média é 10,3 ms, a taxa é 97,09 FPS, o p99 é 10 ms e o 1% low definido acima é 25 FPS. Inverter o p99 produziria 100 FPS e mediria outro indicador.
