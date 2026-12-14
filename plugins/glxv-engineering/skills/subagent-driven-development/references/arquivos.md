# Coordenação por arquivos locais

O [auxiliar de coordenação](../scripts/coordination.py) usa Python 3.10+ e Git no modo `review`. Serve quando o volume ou a duração justificarem arquivos. Execute da mesma raiz de trabalho nas retomadas. Escolha uma pasta privada de temporários já existente, fora das entregas e dos arquivos versionados. Em PowerShell, defina `$skill` com a raiz da skill, `$temporarios` com essa pasta e `$plano` com o caminho do plano UTF-8.

```powershell
$tool = "$skill/scripts/coordination.py"
$opcoes = @('--scratch', $temporarios, '--plan', $plano, '--run-id', 'rodada-a')
python -I $tool @opcoes workspace
python -I $tool @opcoes brief 2
python -I $tool @opcoes review $baseSha $pontaSha
```

Confira `$LASTEXITCODE` e o JSON de cada chamada. Código 2 indica erro, inclusive recorte ausente, intervalo inválido ou arquivo conflitante. O script não despacha agentes nem altera o repositório. As saídas contêm texto local potencialmente sensível. Examine o conteúdo antes de compartilhá-lo. Não use pastas sincronizadas ou controladas por terceiros.

- **workspace** cria uma pasta identificada pela raiz atual, caminho e conteúdo do plano e identificador da rodada. O primeiro registro de `progress.md` identifica essa combinação. Um coordenador mantém o histórico, por exemplo “Tarefa 2 | agente A | base e ponta | testes | achado pendente | próxima ação”. Compare com os arquivos antes de confiar no registro. Para rodadas simultâneas, use identificadores distintos. Uma mudança de plano produz outra pasta. Reconcilie o que ainda vale.
- **brief** extrai o preâmbulo compartilhado e uma tarefa pelo título, por exemplo `## Tarefa 2 — Seletor` ou `### Task 2: Menu`. Use Markdown simples com todos os títulos de tarefas no mesmo nível, números inteiros positivos e cercas fechadas de crases ou tils. Seções de nível igual ou superior encerram a tarefa. Não inclua segredos no preâmbulo. Confira restrições posteriores e títulos fora do formato manualmente.
- **review** exige dois hashes completos de commits, obtidos antes e depois da tarefa com `git rev-parse --verify HEAD`. Verifica ancestralidade e reúne commits, estatísticas e diff com contexto. Use um repositório confiável, local e com histórico suficiente. Limite de 8 MiB por pacote. Se a base divergiu, identifique o recorte correto. Se o diff for maior, faça a leitura por componente. As saídas não incluem o estado local sem commit nem conteúdo binário completo.

Arquivos de recorte e revisão idênticos são reutilizados. Conteúdo diferente no mesmo destino interrompe a escrita. Use outra rodada em caso de conflito. Sem commits, revise o índice, a árvore e os arquivos novos em relação ao inventário inicial. Um histórico vazio não demonstra ausência de mudanças. Preserve evidências úteis e limpe apenas o que pertencer à execução autorizada.
