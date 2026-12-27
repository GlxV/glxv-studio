---
name: verification-before-completion
description: Confira a evidência antes de afirmar que algo foi corrigido, passou nos testes, está pronto para integração ou foi entregue. Use a menor verificação que sustente a alegação.
---

# O que a evidência permite afirmar

Se apenas a compilação passou, responda “A compilação passou. A correção no jogo ainda não foi verificada.” Para confirmar a correção, reproduza a falha original na versão anterior e repita o cenário na nova versão dentro do jogo ou aplicativo. Um teste ignorado não comprova o resultado.

Ligue cada promessa à observação que a comprova. Verifique a versão e o ambiente corretos. Execute a checagem relevante no estado final. Reaproveite somente evidência rastreável que continue válida para os mesmos arquivos, dependências, entradas e condições.

Confira término, código de saída, contagens, omissões e artefatos. Para uma correção, repita o cenário original. Para trabalho delegado, inspecione o diff e valide o conjunto integrado. Quando a promessa envolve interface, execução ou desempenho, observe o sistema correspondente.

Se a prova falhar ou faltar, investigue o que for possível e restrinja o relato ao resultado observado. Por exemplo, “O pacote compilou. A inicialização na GPU alvo ainda não foi testada.”

Escolha só os controles que podem mudar a conclusão. Ao propor a próxima prova, explicite a comparação e o resultado observável, mesmo em respostas curtas.

- Para cada ambiente declarado, valide separadamente a versão final sob carga real e registre a linha de base. Para atribuir um efeito, alterne apenas o fator investigado (recurso desligado e ligado ou versão de referência e candidata), repetindo a mesma carga e janela em condições equivalentes.
- Se desempenho estiver em questão, meça no alvo e reporte variação entre repetições. Para renderização, registre FPS médio, 1% low e a série de frametimes. Para serviços, escolha métricas da carga, como vazão, latência de cauda e erros.
- Suporte individual não comprova interoperabilidade. Só se o contrato exigir operação conjunta, provoque eventos reais entre versões identificadas e confira efeito e sincronização nas duas pontas. Inverta os papéis relevantes, como anfitrião e participante, quando ambos os sentidos forem suportados.

Para relatórios ambíguos, consulte [evidências, filtros e falsas aprovações](references/evidencias.md).
