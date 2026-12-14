# Fazer o teste detectar um defeito real

## Contrato de fronteira

Exemplo hipotético de limite de três tentativas totais. Use uma operação local programada e um relógio controlado. Registre as entradas recebidas e os efeitos reais no chamador.

| Respostas da operação | Resultado a observar | Mutação detectada |
| --- | --- | --- |
| sucesso A | A e uma chamada | repetição após sucesso |
| falha transitória, sucesso B | B e duas chamadas | abandono precoce |
| três falhas transitórias, sucesso C | erro após a terceira, C intocado | uma tentativa extra |
| falha permanente, sucesso D | falha original e uma chamada | classificação indevida |

O número de chamadas importa aqui porque faz parte do limite público. Derive os valores da tabela a partir do requisito. Se o teste lê a própria constante de produção para montar a expectativa, ele pode aceitar um limite errado. Em operações não idempotentes, teste também a ausência de efeito duplicado após uma resposta perdida.

## Onde substituir uma dependência

- Antes de usar um mock, enumere as alterações reais da operação. Se a próxima chamada lê um arquivo gravado na primeira, preserve a escrita em diretório temporário e simule só o serviço externo.
- Forneça dados de teste distintos para sucesso, erro e dados malformados. Verifique campos consumidos adiante, unidades, opcionalidade e ordenação do contrato. Confira a fidelidade do substituto frente a uma amostra conhecida.
- Verifique o resultado no consumidor. Para uma integração, confira argumentos e ordem quando alguém depende deles. A existência do elemento falso só confirma a montagem do teste.
- Mantenha limpeza dos dados de teste nas utilidades de teste. Se preparar os mocks for mais complexo que executar o componente, experimente integração local com recursos descartáveis.

## Código existente e scripts

Compare o mesmo teste na versão anterior e na candidata em cópias autorizadas. Se isso for inviável, aplique uma mutação reversível apenas numa cópia sua e descreva a diferença entre esse ensaio e reproduzir a regressão histórica. Para CLI, verifique saída, código de retorno, arquivos gravados e preservados. Exercite entrada inválida e caminho com espaços no Windows. Para a interface, observe o que o usuário recebe após um erro.
