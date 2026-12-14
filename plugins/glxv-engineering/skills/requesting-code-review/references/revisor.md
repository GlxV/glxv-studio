# Delimitar o diff que o revisor deve ver

Para trabalho linear, guarde o SHA anterior ao início da tarefa. Para uma branch que divergiu, confirme a base pretendida e encontre o ancestral comum. Se houver múltiplas bases ou histórico raso, explique a ambiguidade antes de tratar uma comparação como completa. Use referências confiáveis já resolvidas em hashes de commits.

```powershell
git merge-base --all $base $ponta
git log --oneline "$inicio..$ponta" --
git diff --no-ext-diff --no-textconv --stat $inicio $ponta --
git diff --no-ext-diff --no-textconv -U10 $inicio $ponta --
git status --porcelain=v1 -uall
git diff --no-ext-diff --no-textconv --cached --
git diff --no-ext-diff --no-textconv --
```

Confira o retorno de cada chamada. Defina `$inicio` pelo recorte escolhido. Os últimos três comandos cobrem o estado local atual. Arquivos novos sem rastreamento exigem leitura específica. Compare com o estado inicial para não atribuir alterações de outras pessoas. Verifique separadamente binários, submódulos e arquivos gerados relevantes. Redija informações sensíveis antes de compartilhar qualquer pacote.

## Exemplo de pedido

> Revise em modo de leitura o leitor de perfis entre os dois SHAs fornecidos e a alteração local de `menu.py`. O requisito é manter a ordem ao abrir um perfil antigo em Windows. Confira o contrato em `docs/perfis.md`, o fluxo de erro e os testes indicados no relatório. Não altere arquivos, índice, branch ou HEAD. Trabalhe diretamente, sem delegação. Informe o que ficou fora da análise.

Peça localização, entrada que dispara o problema, consequência, evidência, gravidade e verificação sugerida. Classifique por impacto. Um risco concreto de perda de dados pode bloquear a integração. Falta de teste crítico exige explicar a regressão possível. Preferência de estilo é sugestão. Diferencie problema no requisito, desvio de implementação e hipótese ainda sem prova.

## Exemplo de retorno útil

“Importante em `menu.py`, linha 47. Abrir B, A resulta em A, B porque o consumidor ordena a lista depois da leitura. O teste do leitor passa antes dessa transformação. Cubra a lista exibida com o perfil antigo.” Se não houver achados, declare o alcance e o risco residual. O parecer sobre integração depende também do que foi exercitado.
