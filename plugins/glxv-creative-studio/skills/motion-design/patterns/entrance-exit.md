# Padrões de entrada e saída

## Estratégias de entrada

### 1. Entrada direta (deslizamento)
- Posição + opacidade. Deslocamento de 20-40px + opacidade 0 → posição final + opacidade 1
- Curva ease-out e duração de 200-350ms

| Personalidade | Deslocamento | Curva | Ultrapassagem do alvo |
|------------|--------|--------|-----------|
| Lúdica | 30-50px | ease-out-back | 10-15% |
| Premium | 15-25px | (0.4, 0, 0.2, 1) | 0% |
| Corporativa | 20-30px | (0.2, 0, 0, 1) | 0-3% |
| Enérgica | 40-80px | ease-out-expo | 15-25% |

Origem do movimento — baixo=chegada, direita=avanço, esquerda=volta, cima=menu suspenso/autoridade.

### 2. Entrada por crescimento (aumento de escala)
- Escala + opacidade. Início em 85-95% + opacidade 0 → 100% + opacidade 1
- Duração de 250-400ms

| Personalidade | Escala inicial | Curva | Ultrapassagem do alvo |
|------------|------------|--------|-----------|
| Lúdica | 70-80% | ease-out-back | 10-20% |
| Premium | 95-98% | (0.4, 0, 0.2, 1) | 0% |
| Corporativa | 90-95% | (0.2, 0, 0, 1) | 0-3% |
| Enérgica | 50-70% | ease-out-expo | 15-30% |

Ideal para modais, caixas de diálogo, notificações, painéis flutuantes e dicas de ferramenta.

### 3. Entrada por revelação (recorte/máscara)
- clip-path ou mask + opacity, 300-500ms, ease-out
- Direções — de cima para baixo (drama), da esquerda para a direita (ordem de leitura), do centro para fora (foco), das bordas para dentro (contenção)

### 4. Entrada por montagem (várias partes)
- As partes chegam de posições diferentes, com intervalos de 50-100ms e duração total de 300-600ms
- Ideal para montar ícones, formar logotipos e construir visualizações de dados

## Estratégias de saída

**Regra** — A saída dura 65-75% do tempo de entrada.

### 1. Saída direta (deslizamento)
- Deslocamento de 20-40px + opacidade 0, ease-in, 150-250ms

### 2. Saída por dissolução (desaparecimento gradual)
- Opacidade (+ escala opcional até 98%), ease-in, 150-250ms
- Ideal para saídas suaves, passagem para segundo plano e fusões entre imagens

### 3. Saída por contração (redução de escala)
- Escala de 85-95% + opacidade 0, ease-in, 150-250ms
- Ideal para exclusão, fechamento de modais e dispensa de elementos

### 4. Saída por transferência (afastamento)
- Deslocamento até o destino + redução de escala, ease-in-out, 250-400ms
- Ideal para adicionar ao carrinho, salvar em uma coleção e mover para uma pasta

## Continuidade entre entrada e saída
- Conduza o olhar naturalmente da saída à entrada
- Sempre que possível, aproxime o ponto de saída do ponto de entrada
- Sobreponha saída e entrada por 100-150ms
- Use a mesma família de curvas no par entrada-saída

## Receitas comuns

### Entrada deslizante de notificação
1. Deslize a partir da direita + opacidade (250ms, ease-out)
2. Ultrapasse o alvo em 3-5% (corporativa) ou 10-15% (lúdica)
3. Mostre o ícone (100ms, atraso de 50ms)

### Dispensa de notificação temporária
1. Deslize até a borda + opacidade (180ms, ease-in)
2. Desloque as notificações restantes para cima (200ms, ease-in-out)

### Abertura de menu suspenso
1. Escala em Y de 0→100% (200ms, ease-out)
2. Mostre os itens gradualmente em sequência (intervalos de 30ms, 50ms após o contêiner)

### Transição de página (avanço)
1. A página atual desliza para a esquerda e desaparece gradualmente (300ms, ease-in)
2. A nova página vem da direita e aparece gradualmente (400ms, ease-out, atraso de 100ms)
3. Os elementos compartilhados mudam de forma (400ms, ease-in-out)
