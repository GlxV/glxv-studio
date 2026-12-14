# Identificar a JVM e o grafo resolvido

Escolha comandos conforme os arquivos do projeto. Os exemplos usam PowerShell e wrappers já revisados. Verifique destino e soma de verificação da distribuição, JAR do wrapper, scripts de inicialização, plugins, processadores e repositórios. Mesmo a listagem de tarefas pode configurar e executar código. Para um projeto experimental, isole diretórios de trabalho e caches em vez de alterar o computador.

```powershell
Get-Command java,javac -All | Select-Object Name,Source
& "$env:JAVA_HOME/bin/java.exe" -version
.\gradlew.bat --version
.\gradlew.bat -q javaToolchains
.\gradlew.bat :app:dependencyInsight --dependency guava --configuration runtimeClasspath
.\gradlew.bat :app:test --tests '*ParserTest' --rerun-tasks --stacktrace
```

Compare o caminho do executável com o daemon, o JDK configurado na IDE, `org.gradle.java.home` e as toolchains do projeto. Um JRE pode ter `java` sem `javac`. A JVM do daemon precisa suportar a versão do Gradle e os plugins. Confira a [matriz do Gradle](https://docs.gradle.org/current/userguide/compatibility.html) da versão efetiva. Trocar o alvo do compilador não corrige um plugin que falha ao inicializar.

Este exemplo em Groovy DSL compila com JDK 21 e executa os testes no Java 17.

```groovy
java { toolchain.languageVersion = JavaLanguageVersion.of(21) }
tasks.withType(JavaCompile).configureEach { options.release = 17 }
tasks.withType(Test).configureEach {
    javaLauncher = javaToolchains.launcherFor { languageVersion = JavaLanguageVersion.of(17) }
}
```

Confira se a JVM de testes foi encontrada e se a resolução automática de JDK é aceitável. `--release` limita linguagem, formato e APIs de plataforma disponíveis. Dependências de terceiros, agentes e processadores têm requisitos próprios.

No Maven, compare `.\mvnw.cmd -v`, o JDK escolhido por [toolchains](https://maven.apache.org/guides/mini/guide-using-toolchains.html), `maven.compiler.release` e a JVM do Surefire/Failsafe. Use `.\mvnw.cmd dependency:tree -Dscope=runtime` para localizar a dependência efetiva. Consulte o POM efetivo apenas se necessário e filtre dados privados. `verify` inclui as fases anteriores, mas a execução de testes de integração depende das metas configuradas.

## Quando as versões parecem corretas

- Compare `compileClasspath`, `runtimeClasspath` e `testRuntimeClasspath` no subprojeto afetado. Verifique variante, restrição da BOM, resolução transitiva, exclusões e versões substituídas. Para processadores de anotações, examine a configuração própria.
- Confira descoberta de testes, engine, launcher e quantidade executada no XML. `NO-SOURCE`, `UP-TO-DATE`, `FROM-CACHE` e suítes vazias não demonstram uma nova execução. Se faltam dependências offline, registre as coordenadas e o repositório permitido. Preserve caches de outros projetos.
- Para reprodutibilidade, fixe distribuição e dependências com hashes verificados, controle a codificação e entradas geradas, ordene arquivos e elimine datas variáveis. Compare SHA-256 de dois builds em raízes limpas. Se divergir, compare entradas ZIP, manifesto e dados gerados antes de atribuir a causa.

Fontes úteis · [Toolchains](https://docs.gradle.org/current/userguide/toolchains.html), [grafo de dependências](https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html), [testes JVM](https://docs.gradle.org/current/userguide/java_testing.html) e [javac](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html).
