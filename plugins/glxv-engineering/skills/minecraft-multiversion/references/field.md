# Falhas que mudam de uma versão para outra


| Fronteira | O que comparar |
|---|---|
| Vanilla e GLXV | Versão de protocolo, namespace real, símbolos por descritor JVM, loader da classe e pacote em uso. Um launcher pode carregar outra build. Trate 1.16.1 como linha própria. |
| Fabric | Versão do Loader e API, entrypoint client/common, mixin config e refmap quando aplicável, access widener e namespace no JAR remapeado. Verifique mudanças do toolchain antes de presumir remap. |
| Forge e NeoForge | Metadata e intervalos de runtime próprios de cada versão, registro no barramento adequado, ordem de carregamento e distribuição física. Teste servidor dedicado sem carregar tipos gráficos no common. |
| Mixin | Classe, overload, descritor, ponto de injeção e cardinalidade. Inspecione o bytecode resultante em ambiente de desenvolvimento se o alvo desaparecer. Evite mascarar injeção ausente com tolerância global. |
| HUD | Matriz e estado de render restaurados, escala GUI, interpolação por tick, troca de dimensão e recarga de recursos. Compare imagem e tempo de quadro separadamente. |
| Rede | Cliente local, anfitrião LAN, convidado e dedicado têm autoridades distintas. Verifique registro do canal, validação do payload, mudança para a thread correta e reconexão. |

Bisseque mods em perfis copiados mantendo grupos de dependências. Reconfirme o par mínimo e o conjunto completo. Não abra o save original em outra versão. Consulte as referências da linha alvo em [Fabric](https://docs.fabricmc.net/develop/), [Forge](https://docs.minecraftforge.net/) e [NeoForge](https://docs.neoforged.net/).

## Controle de LAN

O servidor integrado roda dentro do cliente físico. Um campo estático pode fazer o anfitrião parecer sincronizado enquanto o convidado não recebe nada. Compare anfitrião novo, convidado remoto e servidor dedicado nas mesmas versões suportadas. Registre lado lógico, thread, tick, ID da conexão e sequência de eventos na build de teste. Siga uma mudança desde a aceitação no servidor até recebimento, aplicação e desenho no cliente. Reconecte com outro ID de sessão para revelar estado antigo. Um pacote recebido sem desenho aponta para outra fronteira que a ausência de envio no servidor.

Calcule o hash do JAR implantado com `Get-FileHash -Algorithm SHA256 -LiteralPath $jar` ou `sha256sum "$jar"`. Confira os metadados do loader com `jar tf`. O nome do arquivo não basta. Comprove o suporte por loader antes de testar combinações mistas quando o contrato exigir.

[Fabric](https://docs.fabricmc.net/develop/networking) · [Forge](https://docs.minecraftforge.net/en/latest/concepts/sides/) · [NeoForge](https://docs.neoforged.net/docs/concepts/sides/)
