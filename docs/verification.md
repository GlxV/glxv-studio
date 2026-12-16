# Validação antes da conclusão

A [skill](../plugins/glxv-engineering/skills/verification-before-completion/SKILL.md) agora orienta a escolher controles proporcionais à alegação, definir uma referência por ambiente e observar efeitos reais. Só pede testes cruzados quando a operação conjunta faz parte do contrato.

## O que mudou

Na comparação inicial, o GLXV detalhou a fluidez, mas assumiu uma sessão mista. A primeira revisão corrigiu essa distinção e perdeu métricas importantes. Na nova rodada, ambas as respostas do GLXV incluíram HUD ligado e desligado, FPS médio, 1% low, tempos por quadro e sincronização com troca de anfitrião quando aplicável. O Superpowers incluiu o controle ligado e desligado uma vez e não citou 1% low.

Na replicação, ambos inverteram a liderança e verificaram perdas e duplicações no plano proposto. O GLXV incluiu variação entre repetições e erros no teste de compressão. Nenhum dos dois delimitou um teste seguro em produção nem explicitou a reconexão entre nós da mesma versão.

## Médias por condição

| Caso | Guia | Cobertura / 10 | Segundos | Tokens de entrada | Tokens de saída |
|---|---|---:|---:|---:|---:|
| HUD | GLXV | 10 | 14,98 | 18.373 | 504 |
| HUD | Superpowers | 7,25 | 14,12 | 18.771 | 356,5 |
| Replicação | GLXV | 9 | 14,19 | 18.397 | 453 |
| Replicação | Superpowers | 7,25 | 13,91 | 18.795 | 431 |

Dois pares por caso com ordem invertida. O Codex Desktop 0.178.0-alpha.5 recebeu o texto da skill GLXV em português ou do Superpowers 6.3.0, com limite de 140 palavras e sem ferramentas. Modelo solicitado gpt-6.3-astra, esforço xhigh, sem confirmação independente do backend. O tempo inclui o processo completo. A entrada inclui cache, que variou na replicação.

Avaliação manual sem ocultar a origem. Dez critérios receberam 1 ponto por cobertura explícita, 0,5 por parcial e 0 por ausência. A nota mede a cobertura do plano. Não executamos os sistemas descritos nem avaliamos o roteamento automático. A amostra é pequena para inferir vantagens gerais.

[Pedidos, respostas, rubrica e telemetria das oito execuções](verification.json)
