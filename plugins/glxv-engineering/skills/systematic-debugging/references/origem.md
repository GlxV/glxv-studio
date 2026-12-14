# Onde o dado divergiu pela primeira vez

Parta da exceção mais próxima da falha original, seguindo causas encadeadas e logs anteriores ao erro final. Anote o valor inválido, seu produtor e o último valor correto. Suba pela pilha até a primeira transição errada. Em filas e processos, correlacione pedido, produtor, consumidor, versão e ordem dos eventos. Relógios de máquinas diferentes podem divergir.

## Exemplo de configuração

A compilação encontra uma biblioteca e o aplicativo falha ao carregá-la. Compare o artefato resolvido, o empacotado e o efetivamente carregado por nome, versão e hash. Se os dois primeiros coincidem, teste iniciar a mesma cópia com um caminho de carga controlado. Evite reconstruir tudo antes de preservar o artefato que falhou. Uma exceção secundária na limpeza pode ocultar o primeiro erro.

## Exemplo de efeito no disco

Um teste grava na raiz do projeto. Antes da escrita, capture a pilha, o identificador do teste e se o destino estava ausente, vazio ou relativo. Registre só informações necessárias e sem segredos. Verifique se um inicializador leu uma estrutura de teste antes de ela receber diretório temporário. Um caminho vazio resolvido contra o diretório atual parece válido depois da normalização.

Escolha camadas com funções distintas.

1. Rejeite valores ausentes ou vazios na entrada antes da normalização.
2. Na operação, confirme o destino autorizado, resolvendo o caminho real do ancestral existente e examinando links ou junctions.
3. Na preparação do teste, dê a cada teste uma raiz exclusiva. Restrinja efeitos à cópia descartável.
4. Teste o caminho negativo, confirme a ausência de escrita fora da raiz e retire a instrumentação transitória.

## Se a falha não reaparecer

Registre o denominador, as variações tentadas e o que permanece plausível. Sob urgência, uma reversão autorizada pode restaurar o serviço sem identificar a causa. Preserve evidência para a próxima ocorrência. Só repita operações idempotentes com prazo e limite definidos. O esgotamento do prazo não informa se o outro lado já aplicou uma escrita.
