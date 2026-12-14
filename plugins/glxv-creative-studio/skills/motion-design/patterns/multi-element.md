# Padrões para vários elementos

## Receitas de escalonamento

### Itens de lista
- Deslizamento de 20px para cima + aparecimento gradual (200ms, ease-out), intervalos de 40-60ms, total <400ms para 8 itens

| Personalidade | Duração | Intervalo | Curva |
|------------|---------|---------|--------|
| Lúdica | 250ms | 60ms | ease-out-back |
| Premium | 350ms | 80ms | (0.4, 0, 0.2, 1) |
| Corporativa | 200ms | 50ms | (0.2, 0, 0, 1) |
| Enérgica | 150ms | 30ms | ease-out-expo |

### Cartões em grade
- Escala a partir de 95% + aparecimento gradual (250ms, ease-out), intervalos de 50-80ms na ordem de leitura, +20ms por nova linha
- A sombra chega 50ms após o cartão. Outros padrões incluem partir do centro, priorizar colunas ou usar ordem aleatória

### Itens de navegação
- Deslizamento lateral + aparecimento gradual (180ms, ease-out), intervalos de 30-50ms, total <300ms

### Widgets de painel
```
0ms   — Estruturas provisórias visíveis
100ms — Métrica principal (250ms, ease-out)
200ms — Início dos widgets (200ms cada, intervalos de 60ms)
350ms — Métrica principal concluída, traçado do gráfico (300ms)
500ms — Todos em posição
650ms — Início da pulsação ambiente
```

## Sequências coordenadas

### Modal com conteúdo
0ms — fundo escurece (200ms) → 50ms — escala do modal 95%→100% (300ms) → 200ms — título → 280ms — corpo → 350ms — botões → 400ms — botão de fechar. Conteúdo em ordem de leitura.

### Troca de aba
0ms — indicador desliza (250ms, ease-in-out) + conteúdo anterior desaparece gradualmente (150ms) → 100ms — novo conteúdo vem da direção da aba (200ms) → 150ms — elementos entram em sequência (40ms)

### Acordeão
Ao expandir, a seta gira (150ms), a altura aumenta (250ms) e o conteúdo começa a aparecer aos 50ms (200ms). Os elementos irmãos se deslocam (200ms). Ao recolher, inverta a sequência com ease-in.

### Transição de página
A página atual desliza para a esquerda e desaparece gradualmente (300ms, ease-in) → a nova vem da direita (400ms, ease-out, atraso de 100ms) → o protagonista entra aumentando de escala → o conteúdo entra em sequência (50ms). Opcionalmente, transforme a forma do elemento compartilhado (400ms).

### Arrastar e soltar
Ao arrastar, eleve o elemento (escala 1.03, 150ms) e desloque os demais (200ms). Ao soltar, acomode-o (escala 1.0, 200ms) e feche as lacunas.

## Regras de coreografia

### Sobreposição temporal
0%=metódica | 25%=ágil (padrão) | 50%=fluida | 75%=rápida (enérgica)

### Regras de grupo
- Use a mesma família de curvas. Durações e atrasos podem variar
- Como exceção, as camadas secundária e ambiente podem usar outras curvas

### Origem comum
O movimento parte do ponto de acionamento. Mais perto=primeiro. Mais longe=maior atraso

### Contramovimento

| Ação do protagonista | Contramovimento |
|-----------|---------------|
| Desliza para a direita | Fundo para a esquerda (20-30%) |
| Aumenta de escala | A sombra se espalha |
| Sobe | A sombra desce e suaviza |
| Gira no sentido horário | Ambiente no sentido anti-horário |
| Expande-se | Os elementos irmãos se comprimem |
