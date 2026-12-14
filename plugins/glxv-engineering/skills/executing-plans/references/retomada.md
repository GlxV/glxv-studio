# Retomar um lote sem repetir efeitos

Compare a revisão do plano e a árvore atual com o último registro. Confira branch, HEAD e diferenças locais, incluindo arquivos novos. Um hash de commit por si só não identifica alterações sem commit. Valide ambiente, versões, diretório de execução e permissões antes de confiar em registros antigos. Se mudou um contrato, invalide as evidências dos consumidores afetados.

Um registro curto pode dizer “Lote 2, leitor compatível em `src/perfis.py`. Verificado com `python -m unittest tests.test_perfis` em CPython 3.11. Falta integrar o seletor. O lote 3 depende da nova assinatura.” Anexe saída extensa por referência quando o projeto permitir. Compare com o que realmente existe antes de continuar.

## Exemplo com efeito parcial

Após uma interrupção na geração de três pacotes, só dois arquivos aparecem no destino. Confira origem, versão, resumo criptográfico e leitura de cada pacote. Se o último arquivo for parcial, gere em local novo e valide antes de promover. Não repita a publicação para descobrir se ela ocorreu. Consulte o estado no destino autorizado ou deixe a fase externa pendente.

## Quando revisar o plano

- Uma ferramenta sumiu. Verifique o utilitário de execução do projeto e uma alternativa local equivalente. Registre qualquer diferença de cobertura. Evite instalar globalmente por conveniência.
- A falha existia na base. Compare com o mesmo comando e ambiente. Separe o problema anterior da regressão atual.
- A nova especificação conflita com a tarefa. Atualize a dependência e seu teste. Se a escolha altera o produto e não está definida, isole esse trecho e obtenha a decisão necessária.
- O lote isolado passou, mas o integrado falhou. Reproduza no conjunto, teste a fronteira alterada e atualize o registro. Preserve o estado útil para diagnóstico.
