# Decisões com dependências e sinais de parada


Um typo em ajuda da CLI → confira a linha produzida. Um relatório de corrupção após exportação → congele uma cópia, reproduza, localize se o erro está no mux ou no player e valide uma nova saída até o fim. A extensão do arquivo alterado não mede o risco.

Separe partes independentes por entradas, arquivos que podem mudar e critério de aceitação. Delegar só com autorização e ganho líquido depois de fornecer o contexto, esperar e integrar. Se tudo depende do primeiro diagnóstico, faça-o localmente. Se há trabalho independente, dê ao outro agente um pacote de evidências sem induzir a conclusão. Una os resultados e teste a fronteira comum.

Pare quando o pedido tiver evidência adequada e nenhum risco material novo. Uma dúvida de documentação sobre Java não exige iniciar o jogo. Um pedido para atestar HUD em LAN exige evidência naquela sessão.

## Descoberta e coordenação

O Codex permite seleção explícita ou pelo modelo. Desde a CLI 0.176.0, a lista inicial normalmente omite descrições. Em caso de ambiguidade, consulte o seletor disponível ou mencione `$glxv-engineering:real-runtime-validation`. Evite adivinhar caminhos, habilitar plugins ou carregar o catálogo inteiro.

| Sinal | Primeira ação | Quando aprofundar |
|---|---|---|
| Dúvida sobre Java | Confira a declaração pertinente | O comportamento diverge em execução |
| Falha intermitente | systematic-debugging isola o primeiro estado incorreto | A corrida exige um teste adversarial de ordem |
| Alegação de FPS | benchmark-methodology estabelece uma medição comparável | performance-profiling pode distinguir um gargalo |
| HUD em LAN | minecraft-multiversion identifica a combinação alvo | Há cliente conectado para coletar evidências com mc-pilot |

Na transferência, informe falha observada, revisão de entrada, arquivos que podem mudar, resultado esperado e dúvida pendente.

[Codex · Skills](https://developers.openai.com/codex/skills) · [Codex · Plugins](https://developers.openai.com/codex/plugins/build)
