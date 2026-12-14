# Identificar o checkout que receberá o trabalho

Execute no diretório alvo. Inspecione a saída e o código de cada comando antes de concluir. Evite depender do nome `.git`, que pode ser um arquivo.

```powershell
git rev-parse --show-toplevel
git rev-parse --show-superproject-working-tree
git rev-parse --path-format=absolute --git-dir --git-common-dir
git branch --show-current
git rev-parse --verify HEAD
git worktree list --porcelain
git status --porcelain=v1 -uall
```

Uma raiz de superprojeto indica contexto de submódulo. Decida qual repositório precisa de isolamento. Compare os caminhos absolutos e o registro de worktrees do repositório escolhido. Confirme o caminho físico, inclusive pontos de junção, e a linha `branch` ou `detached`. HEAD destacado não diz quem criou o checkout. Repositório sem primeiro commit não tem uma base pronta. Worktrees compartilham referências e objetos, mas cada árvore tem seu índice. Arquivos locais não registrados não acompanham a nova árvore.

## Criar somente quando necessário

Respeite o método do ambiente hospedeiro e registre o vínculo com a conversa quando exigido. Se o ambiente hospedeiro determinar `git worktree add` e diretório próprio, essa regra orienta o destino. Se um diretório no repositório for permitido, verifique `git check-ignore -v -- .worktrees/exemplo/` na raiz, ajustando para o caminho real. Retorno 1 indica que não foi ignorado. Não altere a política de exclusão por conta própria.

Exemplo PowerShell com variáveis previamente conferidas. `$repo` e `$destino` são caminhos absolutos, `$baseSha` é um hash completo e `$nova` é um nome de branch livre.

```powershell
git -C $repo check-ref-format --branch $nova
if ($LASTEXITCODE -ne 0) { throw 'Nome inválido' }
if (Test-Path -LiteralPath $destino) { throw 'Destino já existe' }
git -C $repo worktree add -b $nova $destino $baseSha
if ($LASTEXITCODE -ne 0) { throw 'Confira o registro antes de tentar novamente' }
git -C $destino rev-parse HEAD
git -C $repo worktree list --porcelain
```

Antes de adicionar, confira também permissões, hooks e filtros do repositório. Para uma branch existente, use o nome disponível sem `-b`. Branch ocupada exige reutilizar o checkout correto ou escolher outra base autorizada. Se o isolamento for indispensável e estiver indisponível, preserve o diretório original.

## Validar a base

Confira os arquivos de versões fixadas, a cadeia de ferramentas e o script de execução do projeto. Execute o teste de referência no diretório novo com os mesmos parâmetros da comparação prevista. Um cache de compilação, porta, arquivo de configuração do usuário ou mundo de jogo compartilhado pode invalidar o isolamento. Redirecione os recursos da tarefa para cópias próprias quando autorizado. Registre origem, caminho, branch, SHA inicial e resultado para facilitar a recuperação.
