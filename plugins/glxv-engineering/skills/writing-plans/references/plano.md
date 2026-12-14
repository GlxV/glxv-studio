# Exemplo de plano verificável

Exemplo hipotético de extensão de um leitor de perfis. Use os nomes comprovados no projeto. Para extração automática, ponha as regras comuns antes da primeira tarefa e use títulos Markdown numerados como abaixo. Mantenha anexos fora da última tarefa se não pertencerem a ela.

**Objetivo** — Ler perfis antigos sem perder a ordem das entradas. A especificação fica em `docs/perfis.md`.

**Restrições globais** — Python 3.11 no Windows. Sem novas dependências. Arquivo do usuário somente para leitura. UTF-8 com ou sem BOM.

## Tarefa 1 — Leitor compatível

- Responsável pelo formato altera `app/perfis.py` e `tests/test_perfis.py`. Sem dependências da interface.
- Consome `pathlib.Path` e expõe `ler(caminho: Path) -> list[str]`. Arquivo ausente propaga `FileNotFoundError`.
- [ ] Com os bytes de teste `EF BB BF 42 0A 41`, espere `["B", "A"]`. Rode `python -m unittest tests.test_perfis` e confirme que a marca aparece indevidamente em B.
- [ ] Trate a codificação na leitura e repita incluindo arquivo sem marca e caminho inexistente. Verifique também os bytes originais.

## Tarefa 2 — Integração no seletor

- Depende da tarefa 1. Responsável pela interface altera `app/menu.py` e `tests/test_menu.py`. Carregar via `ler`, exibir na ordem retornada e mostrar o erro sem substituir a lista anterior se o caminho sumir.
- [ ] Rode `python -m unittest tests.test_menu` e abra o seletor com os mesmos dados de teste. A ordem esperada é B, A. Renomeie apenas a cópia de teste e recarregue. A lista deve permanecer.
- [ ] Rode `python -m unittest discover`. Em regressão, restaure o consumidor anterior apenas nas próprias mudanças e preserve a entrada.

## Como auditar o exemplo

O teste de bytes comprova a leitura. Só o segundo passo demonstra o estado visível. Um plano que manda ordenar no menu contradiria o requisito inicial. Verifique o ponto exato dessa divergência e atualize os testes afetados. Em execução por terceiros, inclua as restrições compartilhadas na entrega. Registre a última tarefa verificada e a evidência, sem impor commits.
