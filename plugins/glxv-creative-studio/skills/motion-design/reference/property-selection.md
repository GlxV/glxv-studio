# Seleção de propriedades

## Posição

| Direção | Significado |
|-----------|---------|
| Para cima | Crescimento, melhoria, aspiração |
| Para baixo | Acomodação, conclusão, firmeza |
| Para a esquerda | Regressão, retorno, partida |
| Para a direita | Progressão, avanço, chegada |
| Em direção ao centro | Foco, convergência |
| Para longe do centro | Distribuição, expansão |

## Escala

| Direção | Significado |
|-----------|---------|
| Aumento | Importância, ativação, proximidade |
| Redução | Perda de prioridade, distância |
| Pulsação | Atenção, batimento cardíaco, vida |
| Respiração | Presença, espera |

## Rotação

| Faixa | Significado |
|-------|---------|
| Pequena (5-15°) | Ajuste sutil |
| Média (45-90°) | Transformação |
| Completa (360°) | Conclusão, processamento |
| Contínua | Atividade em andamento |

## Opacidade

| Direção | Significado |
|-----------|---------|
| Aparecimento gradual | Chegada, habilitação |
| Desaparecimento gradual | Partida, desabilitação |
| Parcial | Papel secundário, estado desativado |

**Regra** — NUNCA use apenas opacidade em mudanças de estado importantes. Combine com posição ou escala.

## Cor

| Transição | Significado |
|-----------|---------|
| Para verde | Sucesso, prosseguir |
| Para vermelho | Erro, parar |
| Para azul | Confiança, ativo |
| Para cinza | Desativado, inativo |
| Clareamento | Ativação, foco |
| Escurecimento | Desativação, segundo plano |

## Propriedades combinadas

| Combinação | Melhor aplicação |
|-------------|----------|
| Posição + Opacidade | Aparecimento/desaparecimento de conteúdo |
| Escala + Opacidade | Cartões, modais, notificações |
| Posição + Escala | Itens selecionados, conteúdo em foco |
| Rotação + Escala | Comemorações, ativação lúdica |
| Posição + Rotação | Transições orgânicas |
| Cor + Escala | Ênfase no estado |

A propriedade primária transmite o significado e a secundária dá acabamento. O ideal é usar duas propriedades.

## Seleção de propriedades por objetivo

| Objetivo | Primária | Secundária | Evite |
|------|---------|-----------|-------|
| Entrada | posição | opacidade | rotação |
| Saída | posição | opacidade | aumento de escala |
| Pressão de botão | escala | cor | posição |
| Passagem do ponteiro | escala ou cor | opacidade | posição |
| Sucesso | escala | cor + opacidade | posição |
| Erro | posição (tremor) | cor | escala |
| Carregamento | rotação | opacidade | posição |
| Alternância | posição | cor | rotação |
| Notificação | posição + escala | opacidade | rotação |
| Exclusão | escala + opacidade | posição | crescimento |
| Seleção | escala | cor, opacidade | rotação |
| Progresso | posição ou escala | cor | opacidade |

## Desempenho

| Propriedade | Desempenho |
|----------|-------------|
| transform (translate, scale, rotate) | Excelente — aceleração por GPU |
| opacity | Excelente — aceleração por GPU |
| color / background-color | Bom — aciona a pintura |
| clip-path | Bom — usa GPU em navegadores modernos |
| width / height | Ruim — provoca recálculo do layout |
| margin / padding | Ruim — provoca recálculo do layout |
| box-shadow | Ruim — pintura custosa |

**Regra** — Prefira transform + opacity em todos os movimentos.
