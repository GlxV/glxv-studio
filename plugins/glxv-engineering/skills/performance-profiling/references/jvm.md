# JFR direcionado

Prefira uma gravação já disponível. Em uma demonstração própria, use o JDK compatível com a aplicação e uma pasta de trabalho privada com um nome de arquivo de saída ainda não utilizado. O exemplo grava até a saída da aplicação ou até atingir a duração, com limite de tamanho. Verifique os parâmetros na versão usada.

```powershell
$recording = '-XX:StartFlightRecording=filename=perfil.jfr,settings=profile,dumponexit=true,duration=30s,maxsize=64m,jdk.InitialEnvironmentVariable#enabled=false,jdk.InitialSystemProperty#enabled=false,jdk.SystemProcess#enabled=false'
& "$jdk/bin/java.exe" $recording -jar demo.jar profile
& "$jdk/bin/jfr.exe" summary perfil.jfr
& "$jdk/bin/java.exe" "$skill/scripts/JfrDigest.java" perfil.jfr glxv.Batch
```

`$skill` é a pasta desta skill. O parâmetro final do [leitor](../scripts/JfrDigest.java) é um tipo adicional de evento para contar. O leitor usa `RecordingFile` em sequência, apresenta até oito métodos pela frequência com que aparecem no topo das pilhas de `jdk.ExecutionSample` e separa amostras sem pilha. Para um processo já em execução, confirme identidade e autorização e consulte `jcmd <pid> help JFR.start`. Evite expor argumentos, caminhos e gravações brutas. Mesmo com os filtros acima, a gravação pode conter dados privados.

## Distinguir hipóteses

| Evidência | Pergunta discriminante |
| --- | --- |
| Muitas amostras em um método | A thread está no caminho crítico durante a janela lenta? Separe amostras próprias das inclusivas, código nativo e tempo esperando. |
| Aumento de heap ou RSS | O conjunto vivo cresce após ciclos de GC comparáveis? Compare taxa de alocação, retenção e memória nativa. Contagem de `ObjectAllocationSample` não equivale a bytes. Examine pesos, tipo e pilha se disponíveis. |
| `GCPhasePause` | Compare horários e duração das pausas com os picos. Evite somar fases aninhadas ou atribuir todo o tempo concorrente de GC a pausas. |
| `JavaMonitorEnter`, `ThreadPark`, I/O | Verifique duração, thread, dono do bloqueio e conclusão que libera a espera. Diferencie fila, leitura lenta e ociosidade normal. |
| JIT e aquecimento | Correlacione `Compilation` e `Deoptimization` com o trecho inicial e repita com a fase estável separada. |

Confira cobertura temporal, frequência, limiares, `DataLoss` e presença de pilhas de chamadas. Zero eventos pode significar filtro, suporte ausente, janela curta ou ausência real. JFR não mede diretamente o tempo de GPU. Se precisar de amostras nativas, CPU ou tempo de parede, verifique [async-profiler](https://github.com/async-profiler/async-profiler) na plataforma disponível. [VisualVM](https://visualvm.github.io/) pode ajudar com threads e heap. Capturas de estado e despejos de heap podem causar pausas e conter dados sensíveis.

Fontes · [java e JFR](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html), [jfr](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jfr.html), [RecordingFile](https://docs.oracle.com/en/java/javase/21/docs/api/jdk.jfr/jdk/jfr/consumer/RecordingFile.html) e [jcmd](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html).
