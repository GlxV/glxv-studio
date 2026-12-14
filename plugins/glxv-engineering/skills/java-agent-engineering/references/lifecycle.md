# Entrada, visibilidade e ciclo de vida

Para a inicialização, confira `Premain-Class` na seção principal do manifesto e `public static void premain(String, Instrumentation)` ou a forma de um argumento. `Agent-Class` refere-se à entrada dinâmica. A exceção não tratada durante `premain` pode abortar a JVM. A falha de um transformador pode deixar a aplicação rodando sem a alteração.

O [leitor de manifesto](../scripts/agent_manifest.py) verifica nome, atributos duplicados, continuação de linhas, presença e número mágico da classe base no próprio JAR. Rejeita cabeçalhos ambíguos ou manifestos acima de 1 MiB. Pacotes que dependem de entrada externa ou apenas versionada exigem inspeção própria. Ele não atesta assinatura, método, dependências, integridade completa ou confiança.

```powershell
& "$jdk/bin/javap.exe" -classpath probe.jar -p -s glxv.probe.DemoAgent
& "$jdk/bin/java.exe" -Xverify:all -javaagent:probe.jar=demo -cp "demo.jar;asm-9.9.jar" glxv.demo.Demo smoke
```

O segundo comando pressupõe os JARs verificados da demonstração na pasta atual. No Windows as aspas preservam o separador de classpath. Quando o caminho contém espaços, passe a opção inteira como um argumento, por exemplo `"-javaagent:$probe=demo"`.

## Carregadores

A identidade da classe inclui o carregador que a define. Delimite alvo por nome interno, carregador, módulo quando necessário e origem esperada. Trate `loader == null` como bootstrap. Evite carregar a própria classe em transformação ou resolver recursivamente dependências por reflexão ou logging no callback. Código inserido resolve símbolos no contexto da classe transformada. Uma classe auxiliar visível ao agente pode ficar invisível para o alvo.

Se houver `LinkageError`, registre a primeira causa, as origens e os carregadores dos dois lados. Investigue versões incompatíveis de ASM, descritores ausentes, pacotes duplicados e acesso entre módulos. Isole dependências quando necessário e respeite licenças. Não abra módulos em massa para esconder uma incompatibilidade.

## Apenas quando a classe já estiver carregada

Avalie reinício controlado antes de alterar uma JVM viva. Para a retransformação, confira `Can-Retransform-Classes`, `isRetransformClassesSupported()` e `isModifiableClass(type)`. Um transformador que precisa rodar novamente deve ter sido registrado com a capacidade apropriada. A JVM reutiliza a saída anterior dos transformadores sem suporte à retransformação. A entrada pode ter pool de constantes reorganizado e já incorporar outros agentes.

Mantenha compatibilidade estrutural, sem criar/remover membros, trocar assinaturas ou hierarquia durante a retransformação. Teste duas passagens e procure duplicação da sonda. Frames em execução podem concluir com código anterior. `removeTransformer` remove o transformador do registro, mas ainda pode haver chamadas em trânsito. A remoção não desfaz o bytecode já instalado. Planeje restauração autorizada ou reinício e confira a saída após a reversão.

Fontes · [Pacote java.lang.instrument](https://docs.oracle.com/en/java/javase/21/docs/api/java.instrument/java/lang/instrument/package-summary.html), [Instrumentation](https://docs.oracle.com/en/java/javase/21/docs/api/java.instrument/java/lang/instrument/Instrumentation.html) e [ClassFileTransformer](https://docs.oracle.com/en/java/javase/21/docs/api/java.instrument/java/lang/instrument/ClassFileTransformer.html).
