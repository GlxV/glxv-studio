# Como revisar uma proposta antes de implementá-la

Defina o caminho normal e um contraexemplo que exponha uma decisão. Se a resposta mudar dependendo da equipe, versão ou ambiente, explicite o limite. Prefira o padrão do projeto quando atender ao pedido. Evite redesenhar componentes vizinhos por conveniência.

## Exemplo de decisão

Uma fila de exportação deve sobreviver ao reinício? A versão em memória atende a prévias descartáveis e simplifica o cancelamento. Persistir a fila recupera trabalhos longos, mas exige identificar versões do arquivo de origem e lidar com saídas parciais. Se a continuidade for requisito, recomende persistir o identificador da entrada, os parâmetros e a última etapa confirmada. Ao reabrir, valide a entrada antes de retomar. Teste com encerramento entre escrita e publicação do arquivo. A saída anterior deve continuar íntegra.

## Especificação para outra pessoa

Quando persistir, siga a convenção do repositório. Registre objetivo, exclusões, opção escolhida e alternativa descartada com a premissa que mudaria a decisão. Para cada componente indique dono do estado, contrato público, dependência, falha e recuperação observável. Identifique consumidores de contratos alterados. Divida projetos maiores em entregas que possam ser demonstradas isoladamente.

Para revisar, tente implementar mentalmente a partir do texto. Aponte a seção e a consequência de cada lacuna. Procure requisitos contraditórios, termos sem medida, funções sem consumidor e comportamentos de erro indefinidos. Vincule cada critério a uma observação. Leve à decisão apenas ambiguidades que possam mudar o resultado. Um plano separado só agrega valor se houver dependências ou riscos de execução.
