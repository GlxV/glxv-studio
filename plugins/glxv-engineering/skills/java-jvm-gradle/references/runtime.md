# Do pacote ao processo

O [auditor de JARs](../scripts/jar_audit.py) usa Python 3.10+ e a biblioteca padrão. Passe os JARs do mesmo classpath, em ordem. O script seleciona a maior versão elegível em `META-INF/versions` quando o manifesto ativa multi-release. Veja [JAR](https://docs.oracle.com/en/java/javase/21/docs/specs/jar/jar.html) e [formato de classe](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-4.html).

| Sintoma | Como discriminar |
| --- | --- |
| `UnsupportedClassVersionError` | Verifique o arquivo carregado e sua versão principal. Java 8, 11, 17 e 21 usam 52, 55, 61 e 65. Em versões modernas, a versão secundária 65535 exige a ativação dos recursos de prévia da mesma versão. |
| `NoSuchMethodError` | Compare nome **e descritor** por `javap -p -s -classpath lib.jar pacote.Tipo`. Confira a origem carregada com `-Xlog:class+load=info` no JDK 9+. |
| `NoClassDefFoundError` | Busque também a primeira `ExceptionInInitializerError`. Um erro de inicialização anterior pode deixar a classe inutilizável apesar de presente. |
| Serviço ausente após shading | Confira fusão de `META-INF/services`, relocação de nomes, recursos, manifesto e eventuais assinaturas. Valide com o mesmo carregador e módulo. |

O auditor lê cabeçalhos e sinaliza nomes repetidos. Não resolve símbolos, serviços, módulos, assinaturas, JARs aninhados ou carregadores separados. Arquivos sem classes podem conter recursos úteis. Para `java -jar`, verifique `Main-Class` e as dependências previstas pelo manifesto ou launcher. Reproduza o comando da distribuição em diretório vazio para expor recursos vindos da IDE.

## Concorrência

Em processo próprio ou autorizado, compare duas ou mais capturas de `jcmd <pid> Thread.print -l` durante o sintoma. Relacione dono do monitor, esperas, fila, pools e progresso. Uma thread estacionada pode estar ociosa. Em pools limitados, procure tarefas esperando filhos enfileirados no mesmo executor. Deadlock de monitor e esgotamento de pool têm sinais distintos.

Reduza corridas com barreiras ou latches, limite o tempo e interrompa as threads de trabalho ao final. Em um incremento compartilhado, `volatile` dá visibilidade, mas o ciclo ler–somar–escrever ainda permite perda de atualizações. Proteja toda a condição que deve permanecer invariável. Confirme o total e a terminação em várias execuções e registre o que a amostragem pode ter perdido.

Veja [garantias de visibilidade](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/package-summary.html) e [jcmd](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html).
