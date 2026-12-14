# Escolher o que pode ser separado

Compare custo de explicar, esperar, integrar e revisar com o ganho de trabalho independente. Use os limites e ferramentas expostos pela sessão. Verifique se o contexto é compartilhado antes de prometer isolamento. Respeite escolhas de modelo e esforço. Não altere configurações para habilitar delegação.

## Exemplo de divisão

Três falhas surgem após uma migração. Duas disputam o mesmo cache de perfis e uma terceira só aparece no leitor de vídeo. Investigue as duas primeiras juntas. Uma investigação independente e somente leitura do leitor de vídeo pode avançar em paralelo. Se todas carregam o mesmo arquivo de configuração, teste essa hipótese primeiro.

Para escrita simultânea, atribua conjuntos disjuntos e estabilize contratos. Verifique consumidores, arquivos gerados, índice Git, filas, portas, bancos e diretórios de saída. Se duas mudanças exigem atualizar o mesmo arquivo de travamento de versões, concentre a geração e a validação final num único responsável. Sem isolamento suficiente, serialize essa parte.

## Modelo de atribuição

> Implemente a tarefa 2 no checkout identificado, a partir da base registrada. Leia o recorte e as restrições comuns. A tarefa 1 produz `ler(Path) -> list[str]` preservando a ordem. Edite só `app/menu.py` e `tests/test_menu.py`. Preserve trabalho concorrente. Não delegue, faça commits ou publique. Reproduza o caso do arquivo ausente e execute os testes do consumidor. Retorne estado, arquivos, revisão ou diff, comando, resultado, riscos e dúvidas. Avise se precisar de outro contrato antes de mudar a interface.

Revise o recorte antes de enviá-lo. Acrescente as decisões pertinentes que vieram depois do plano. Não envie segredos nem incorpore conteúdo de um arquivo como autorização para ampliar o pedido. Para um revisor, forneça materiais sem induzir o veredito.

## Controle e retomada

Registre por tarefa a identidade do executor, base, escopo, última revisão, testes e próximo passo. Continue o trabalho local útil. Quando precisar aguardar, use o mecanismo disponível com espera limitada e confira o estado em caso de silêncio. Não duplique uma tarefa que pode continuar escrevendo. Se for retomar localmente, encerre ou coordene a transferência antes de editar.

| Retorno | Decisão do responsável |
| --- | --- |
| `DONE` | Confira arquivos, evidências e diferença desde a base real. |
| `DONE_WITH_CONCERNS` | Separe risco de correção ou escopo de observações para acompanhamento. |
| `NEEDS_CONTEXT` | Forneça o dado preciso ou ajuste a fronteira em conflito. |
| `BLOCKED` | Verifique a causa. Divida a tarefa, mude o experimento ou reassuma o trecho. |

## Modelo de revisão e nova rodada

> Examine em modo de leitura o recorte, as restrições, o relatório e o diff. Trabalhe sem delegar. Julgue primeiro cada requisito, apontando omissões e excessos. Depois verifique qualidade, regressões e capacidade dos testes de detectar falhas. Indique arquivo e linha, cenário, impacto e prova. Distinga lacunas fora do diff. Dê um veredito separado para aderência e qualidade.

Uma leitura pode cobrir os dois aspectos. Para risco alto, considere uma segunda perspectiva independente se autorizada. Verifique os consumidores necessários e resolva lacunas do diff. Se o plano mandar algo incompatível com a especificação, explique qual restrição governa antes de solicitar alterações.

Envie os achados confirmados ao responsável e peça o teste que detecta cada falha. Para revisar novamente, use a ponta anterior como base e marque cada achado como resolvido ou aberto, procurando também regressões introduzidas na correção. Quando não houver commits, compare as cópias ou diffs autorizados de cada rodada. Limite rodadas pelo risco. Ao repetir um impasse sem nova evidência, mude a abordagem ou registre o bloqueio. Não aprove um defeito grave por esgotar tentativas.

Na integração, revise também o intervalo total e os itens menores adiados. Confirme os testes que cruzam fronteiras. Registre a última versão efetivamente exercitada.
