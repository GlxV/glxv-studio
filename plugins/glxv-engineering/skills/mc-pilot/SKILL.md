---
name: mc-pilot
description: "Teste ou inspecione Minecraft com mct quando for preciso observar cliente, servidor, GUI, HUD ou ações de jogador em um ambiente real autorizado."
---

# MC Pilot

Não envie comandos se o mct apontar para um cliente antigo, pessoal, ambíguo ou sem autorização. Preserve o cliente e as configurações padrão. Identifique a instância de teste autorizada pelo projeto, caminho e ID do cliente com consultas somente de leitura. Só retome o controle quando os três coincidirem.

Use `mct --cli-version`, `mct schema`, `mct info` no projeto e `mct client list` antes de controlar uma instância. Confira perfil, loader, versão, lado e alvo. `mct status all` e, quando apropriado, uma consulta de estado confirmam conexão. Um perfil configurado, um cliente iniciado e um jogador dentro do mundo são estados diferentes. Em CLIENT_NOT_RUNNING declare a lacuna. Não inicialize um projeto em instalação pessoal.

Para validar, defina ação, condição observável e controle. Aguarde eventos ou mudanças de estado com timeout. Registre versão da bridge, log com cursor novo, captura para HUD e confirmação do servidor para efeitos autoritativos. Em falha, correlacione último evento e log antes de repetir. Para desempenho, separe o custo do piloto e da captura com ensaios pareados e profiler.

Exemplo — para testar um menu após reconexão, confirme o mundo e tela, abra o menu, aguarde o evento correto, confira slots e captura, reconecte só no ambiente de teste e repita. Limpe apenas o que iniciou. Não mude autenticação, portas, mundos, contas ou permissões pessoais.

Consulte o [guia de operação](references/operacao.md) para bootstrap isolado, proxy, testes, capturas e limpeza, ou a [tabela de comandos](references/commands.md). Os exemplos Bash precisam de adaptação no PowerShell. Use o schema instalado em caso de divergência. [Integração com validação e medição](references/integracao.md).

Se o mct aponta para um cliente pessoal antigo, responda “Deixe o cliente pessoal intacto. Primeiro identifique a instância de teste autorizada.” Não feche, reinicie, reconfigure nem controle o cliente pessoal.
