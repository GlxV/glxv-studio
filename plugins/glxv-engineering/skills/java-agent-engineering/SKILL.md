---
name: java-agent-engineering
description: Criar, revisar e validar agentes Java autorizados com Instrumentation, ASM e transformadores. Use para premain, retransformação, carregadores de classes, VerifyError, LinkageError ou custo de instrumentação. Para dependências comuns sem transformação use o diagnóstico de build Java.
---

# Instrumentação Java

Delimite a aplicação autorizada, o carregador, a versão do JDK e o efeito observável. Prefira uma JVM descartável iniciada com `-javaagent` para desenvolver e reproduzir. Não deduza permissão para anexar a outro processo.

- **Inicialização.** Em Python 3.10+, `python -B scripts/agent_manifest.py probe.jar --expect glxv.probe.DemoAgent` inspeciona o JAR sem executá-lo. Confira o ponto de entrada, as capacidades solicitadas e a origem de dependências em [carregamento e retransformação](references/lifecycle.md).
- **Alteração de classe.** Filtre antes de analisar bytes. Use o nome interno, método e descritor exatos. Retorne `null` quando o alvo não corresponder. Consulte [ASM, validação e custo](references/bytecode.md) quando houver mudança de frames, verificação ou regressão.
- **Aceitação.** Rode controle sem agente, sonda desativada e sonda ativa. Compare a saída funcional e um efeito independente da sonda. Teste uma classe ou sobrecarga parecida que deve permanecer intacta. Registre versão, flags e resultados por JVM.

**Exemplo** · Ao contar chamadas a `mix(long,int)` no programa de demonstração, exija três observações com o mesmo checksum do controle. Uma saída correta com zero observações pode indicar falha silenciosa do transformador. Para desfazer o teste, encerre a JVM da demonstração e inicie outra sem o agente.
