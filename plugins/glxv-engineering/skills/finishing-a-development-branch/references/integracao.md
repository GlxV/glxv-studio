# Decidir com base no estado real

Registre a raiz atual, o SHA, a branch e os worktrees antes de mudar de diretório. Confira `git worktree list --porcelain`, `git status --short --branch -uall` e o destino informado no pedido ou no PR. A referência de acompanhamento de uma branch pode ser apenas sua cópia remota. `git merge-base --all $base $ponta` mostra ancestrais, sem identificar sozinho a intenção. Examine `git log --oneline --left-right "$base...$ponta" --`.

## Caminhos de fechamento

- **Preservar.** Informe caminho, branch ou SHA destacado, mudanças não registradas e verificações faltantes. Se o ambiente for efêmero, avise sobre o risco de perda e use apenas formas de retenção autorizadas.
- **Integrar localmente.** Verifique que a árvore da base está livre de mudanças alheias e que os dois SHAs conferem. Use a estratégia acordada no checkout correto. Se a intenção é avanço linear, `git merge --ff-only $ponta` recusa divergência. Em falha, examine o estado e mantenha a origem. Repita as verificações sobre o resultado. Um teste quebrado após o merge exige diagnóstico antes de publicar ou limpar.
- **Publicar e abrir PR.** Confirme repositório, destino, permissões e conteúdo a transmitir. Verifique se já há um PR. Use o fluxo e o modelo do projeto, com testes e limites reais. Valide o SHA remoto e o endereço retornado. Se só o push funcionar, registre esse estado antes de tentar criar o PR novamente. Em rejeição por divergência, investigue a ponta remota. Não force a atualização.
- **HEAD destacado.** Confira quem gerencia a árvore. Se for preciso dar nome ao trabalho, preserve o SHA em uma referência autorizada ou use a ação própria do ambiente hospedeiro. Alterações sem commit não são incluídas ao publicar um SHA.

## Limpeza é uma decisão separada

Para descarte solicitado, enumere commits exclusivos, alterações locais, arquivos novos e ignorados em risco. Confirme o alvo e a autorização para essas perdas. Um caminho com nome conhecido não comprova propriedade. Checkout externo, compartilhado, bloqueado ou com submódulos exige verificar o responsável antes de agir.

Exemplo de recusa segura após um merge. `git -C $origem status --porcelain=v1 -uall --ignored=matching` revela um diretório ignorado com evidências. Preserve-o antes de qualquer remoção. Confira se não há processos usando a árvore. Só quando seguro e autorizado, de fora dela, use `git -C $repo worktree remove $origem`. Em recusa, reavalie os arquivos sem forçar. Verifique o registro final. Para remover uma branch já integrada, confirme inclusão dos commits na base pretendida e use `git branch -d` com o nome exato se autorizado. Evite limpeza global de outros registros.
