---
name: java-jvm-gradle
description: Diagnosticar e implementar builds, empacotamento, compatibilidade entre JDKs, dependências ou concorrência em Java com Gradle ou Maven. Use para falhas de compilação, testes, execução e classpath. Edições triviais de texto em Java dispensam esta skill.
---

# Java, JVM e Gradle

Localize a primeira etapa que diverge do esperado. Ao reproduzir um erro, guarde a tarefa, a primeira causa útil e a versão do artefato que realmente falhou. Confira a origem de wrappers, plugins e scripts antes de executar um build desconhecido, inclusive offline.

- Para divergências entre IDE, CI e terminal, separe o JDK que executa o build, o compilador, o alvo de `--release` e a JVM dos testes ou da aplicação. Escolha o ajuste de menor alcance. Veja [toolchains e dependências](references/build.md).
- Se o teste passa e o pacote falha, examine o JAR final e a ordem do classpath. `python -B scripts/jar_audit.py --release 17 app.jar lib.jar` lê cabeçalhos sem carregar classes. Código 1 indica conflitos ou versões suspeitas e 2 indica entrada inválida. Veja [empacotamento e concorrência](references/runtime.md).
- Para travamentos ou resultados intermitentes, procure a relação de sincronização ausente ou a espera circular. Preserve o cenário concorrente no teste de regressão.

Confirme o conserto com a menor reprodução e, quando o erro ocorrer no pacote, execute esse pacote na JVM afetada. Identifique tarefas em cache, testes ignorados e versões ainda sem execução. Uma mudança de toolchain pode mascarar dependência incompatível.

**Exemplo** · “O build usa Java 21 e preciso distribuir para Java 17.” Verifique as APIs e dependências acessíveis ao alvo 17, compile com `--release 17` e teste a distribuição no Java 17.
