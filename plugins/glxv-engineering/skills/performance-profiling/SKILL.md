---
name: performance-profiling
description: Investigar com perfis e rastros a causa de lentidão, engasgos, latência, contenção, uso de CPU/GPU, memória ou I/O em Java e programas nativos. Use para localizar gargalos. Para desenhar uma comparação estatística entre versões use benchmark-methodology.
---

# Diagnóstico de desempenho

Defina o sintoma observável, o trecho da execução e a unidade. Escolha uma captura curta que inclua o problema e um intervalo saudável. Verifique ferramenta, permissões, relógio, filtros e carga extra da coleta antes de atribuir causa.

- JVM com gravação local autorizada → [JFR, alocação, JIT e bloqueios](references/jvm.md). Um JDK 17+ pode executar `java scripts/JfrDigest.java perfil.jfr` para contar eventos e listar métodos no topo das pilhas amostradas.
- Aplicação nativa, GPU ou travadas na apresentação → [Windows, frames e recursos](references/windows.md). Escolha um rastro segundo a hipótese, sem iniciar coletores globais por rotina.

Relacione o caminho crítico ao intervalo ruim. Uma thread com alto uso de CPU pode estar fora desse caminho. Registre o que a ferramenta não observa e qual medição diferencia as hipóteses restantes. Após qualquer correção, repita a carga e valide a métrica percebida com a coleta pesada desligada.

**Exemplo** · “O p99 do tempo por quadro piora ao carregar mapas.” Sincronize as pausas e leituras com os frames lentos. Se os eventos estiverem desabilitados ou sem amostras suficientes, informe a lacuna e escolha uma captura melhor antes de ajustar o heap.
