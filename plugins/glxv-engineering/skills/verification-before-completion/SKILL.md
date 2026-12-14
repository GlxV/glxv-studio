---
name: verification-before-completion
description: Confira a evidência antes de afirmar que algo foi corrigido, passou nos testes, está pronto para integração ou foi entregue. Use a menor verificação que sustente a alegação.
---

# O que a evidência permite afirmar

Ligue cada promessa à observação que a comprova. Verifique a versão e o ambiente corretos. Execute a checagem relevante no estado final. Reaproveite somente evidência rastreável que continue válida para os mesmos arquivos, dependências, entradas e condições.

Confira término, código de saída, contagens, omissões e artefatos. Para uma correção, repita o cenário original. Para trabalho delegado, inspecione o diff e valide o conjunto integrado. Quando a promessa envolve interface, execução ou desempenho, observe o sistema correspondente.

Se a prova falhar ou faltar, investigue o que for possível e restrinja o relato ao resultado observado. Por exemplo, “O pacote compilou. A inicialização na GPU alvo ainda não foi testada.”

Separe suporte individual de interoperabilidade. Estabeleça uma linha de base por ambiente. Só teste a combinação cruzada quando fizer parte do contrato e registre os dois lados. Dois testes isolados aprovados deixam a interação em aberto.

Para relatórios ambíguos, consulte [evidências, filtros e falsas aprovações](references/evidencias.md).
