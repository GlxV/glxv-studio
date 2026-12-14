# Verificação de bytecode e custo

| Falha | Próxima evidência |
| --- | --- |
| O agente iniciou e nada mudou | Confirme o carregamento do alvo após registro, nome interno como `glxv/demo/Workload`, loader, origem e descritor `(JI)J`. Meça acertos e descartes sem imprimir dados do método. |
| ASM rejeita o major | Confira a versão da biblioteca efetivamente carregada e o [suporte ao formato](https://asm.ow2.io/versions.html). A versão da API de visitante e a versão da classe têm funções distintas. |
| `VerifyError` | Localize o offset, compare `javap -c -p -v` antes e depois e reconstrua pilha, tipos locais e destinos de saltos. Confira caminhos excepcionais, slots duplos e o uso de `this` antes de inicialização em construtores. |
| Carrega, mas quebra ao chamar | Verifique o acesso e a resolução do helper no loader real, incluindo inicialização estática, módulos e descritor. Execute o ramo transformado. |

Nunca modifique o array fornecido pela JVM. Uma chamada estática `()V` inserida na entrada de um método comum sem novos ramos pode preservar o tamanho da pilha e os frames. Se houver desvio, novo handler ou mudança de locais, recalcule o necessário. `COMPUTE_MAXS` não recalcula frames. Com `COMPUTE_FRAMES`, garanta resolução segura da superclasse comum no contexto do alvo, sem definir a classe em transformação. Um visitante deve preservar os atributos e a versão compatíveis com o runtime.

Quando disponível, use `CheckClassAdapter` com as dependências compatíveis de ASM e o classpath completo. Teste também com `-Xverify:all`, carregamento e invocação reais. Inclua retorno, exceção e um alvo alheio. Se a instrumentação observar erros, preserve a exceção original. Evite guardar referências fortes a classes e loaders durante recargas.

Separe tempo de inicialização e transformação do custo recorrente. Compare a mesma carga em JVMs novas e alternadas, com e sem coleta. Verifique alocações por evento, contenção dos contadores, perda de eventos, efeitos no JIT e crescimento após recargas. Um teste de contagem não quantifica overhead.

Veja [FAQ do ASM](https://asm.ow2.io/faq.html) e [formato e verificação de classes](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-4.html).
