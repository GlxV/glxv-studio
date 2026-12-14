---
name: real-runtime-validation
description: "Verifique comportamento real de aplicativos, jogos, interfaces ou artefatos quando uma alegação depender da execução no ambiente de uso."
---

# Validação no aplicativo

Traduza a promessa em uma observação que possa falhar. Identifique exatamente artefato, versão, cenário e ambiente. Quando houver meios, execute o produto, provoque o comportamento e compare antes/depois e um controle negativo. Use dados descartáveis. Capture saída, código de retorno, tempo e a evidência que distingue sucesso de mera inicialização.

Associe cada conclusão à sua camada. O build comprova a geração do artefato. Teste unitário isola lógica. Integração verifica fronteiras. E2E percorre o fluxo e ainda pode usar serviços falsos. A validação em execução real exige usar o produto no ambiente declarado. Evidência visual exige observar a saída relevante. Desempenho exige medição. Compatibilidade exige evidência para cada combinação declarada.

Se o ambiente bloquear, registre a etapa exata e o que sobrou sem prova. Uma captura de menu não prova HUD em partida. Um log sem erro não prova que uma interação foi entregue.

[Provas por plataforma e controles negativos](references/field.md)

**Exemplo** — Verifique no executável empacotado se a preferência sobrevive ao reinício.
