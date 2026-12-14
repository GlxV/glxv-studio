# CPU, GPU, memória e apresentação no Windows

Separe taxa de produção, apresentação na tela e latência de entrada. Registre cena, resolução, janela, resolução dinâmica, limitador, VSync/VRR, geração de frames, driver, modo de energia e captura em segundo plano. Para relacionar rastros use um marcador comum e converta relógios e unidades. Não alinhe apenas pelo número da linha.

## Escolha o instrumento

- **PresentMon** · Se disponível, confira versão e ajuda, selecione o processo e a cadeia de apresentação (swap chain) corretos. Inspecione o [esquema CSV](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md). `MsBetweenPresents` mede o intervalo entre chamadas a Present. `DisplayedTime` descreve o tempo efetivamente exibido e pode conter `NA`. Conte e explique descartes e frames gerados, sem converter ausências em zero. Um pico nesse CSV sozinho não identifica a causa.
- **Windows Performance Recorder e Analyzer** · Para CPU nativa, selecione CPU amostrada e símbolos correspondentes à build. Para esperas, examine escalonamento e tempo que a thread passa pronta para executar. Para I/O, compare início, fila e duração das operações com falhas de página. Capture só os provedores necessários. Confira sessões existentes antes de iniciar ou parar rastros ETW e não encerre sessões alheias.
- **GPU e VRAM** · Com suporte disponível, use linha do tempo de GPU, filas e marcadores da aplicação. Consulte NVIDIA Nsight Systems para sincronização e Nsight Graphics para um frame gráfico compatível. Compare carga por unidade de processamento, tempo de GPU, cópias, orçamento, residência e remoções da memória de vídeo. Alocação alta de VRAM, uso total de GPU ou RAM comprometida isoladamente não identificam saturação ou vazamento.

**Experimento curto** · Mantenha a mesma rota e reduza apenas a resolução interna. Uma queda simultânea no tempo de GPU e no intervalo entre frames sustenta a hipótese de custo de renderização. Sem mudança, confira limitador, espera pela apresentação e thread principal. Um limite imposto por VSync pode esconder a diferença. Registre também aquecimento e compilação de shaders.

Se faltarem permissões, símbolos ou suporte de hardware, restrinja a conclusão aos sinais medidos. Evite instalações, elevação ou alterações de driver apenas para completar uma coleta.

Fontes · [Windows Performance Toolkit](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/), [PresentMon](https://github.com/GameTechDev/PresentMon) e [Nsight Systems](https://docs.nvidia.com/nsight-systems/UserGuide/index.html).
