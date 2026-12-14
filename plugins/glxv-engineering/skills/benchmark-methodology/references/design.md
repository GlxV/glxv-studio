# Desenho experimental proporcional

Escolha uma métrica primária com direção de melhora, um cenário e um critério de equivalência funcional. Separe tempo para iniciar, latência de uma operação, vazão sob carga e estabilidade de frames. Para latência de serviço, registre concorrência, taxa oferecida, filas, erros e timeouts. Um cliente que espera cada resposta antes de enviar a próxima pode ocultar pausas sob carga constante.

## Comparação A/B

1. Registre build ou hash, hardware, SO, versões do runtime e driver, flags, potência, temperatura se observável, carga concorrente, entrada e semente. Fixe os fatores controláveis. Documente cache frio ou aquecido e descarte mudanças que violem a equivalência.
2. Faça um piloto. Examine a série temporal para definir uma janela de aquecimento e uma duração úteis. Se o objetivo for medir a partida a frio, preserve essa partida e meça cada tentativa em processo novo. Perfis pesados ficam em uma rodada separada.
3. Defina orçamento de repetições ou alvo de precisão antes da comparação. Intercale pares AB e BA ou sorteie a ordem de forma reproduzível. Evite medir todos os A antes dos B. Mantenha pares com a mesma entrada. Repita em blocos se houver deriva térmica.
4. Calcule uma estimativa por execução. Para tempo, `100 × (A − B) / A` dá redução percentual com A positivo. Para a vazão, use `100 × (B − A) / A`. Relate diferenças por par, mediana e dispersão. Se houver repetições independentes suficientes, estime um intervalo reamostrando pares inteiros. Informe método, semente e tamanho. Muitos frames da mesma sessão não viram muitas sessões independentes.
5. Se a dispersão ou um confundidor impedir distinguir efeito de ruído, classifique o resultado como inconclusivo. Evite escolher a melhor rodada. Uma alteração na correção funcional invalida a comparação de desempenho.

## JVM

Em microbenchmarks que orientam decisões, considere um projeto isolado de [JMH](https://github.com/openjdk/jmh), com processamento de anotações, parâmetros, forks, iterações de aquecimento e medição declarados. Evite que o compilador elimine ou pré-calcule o trabalho. Retorne ou consuma o resultado, varie a entrada sem medir a preparação e inspecione o código gerado se o resultado parecer impossível. [Forks separados](https://github.com/openjdk/jmh/blob/master/jmh-samples/src/main/java/org/openjdk/jmh/samples/JMHSample_12_Forking.java) ajudam a isolar perfis de otimização.

Uma demonstração offline pode cronometrar lotes longos com `System.nanoTime()`, saída verificada e JVM nova por rodada. Registre duração, operações por lote, flags de GC e heap. A divisão pelo tamanho do lote fornece custo médio amortizado daquela cadeia. Não deduza a distribuição das latências individuais ou a velocidade da aplicação completa.
