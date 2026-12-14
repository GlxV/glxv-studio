# Tabelas de tempos e curvas de aceleração

## Duração por tipo de elemento

| Elemento | Duração |
|---------|----------|
| Dica de ferramenta / microfeedback | 80-120ms |
| Botão / interruptor | 120-180ms |
| Transição de ícone | 150-250ms |
| Entrada/saída de cartão | 200-350ms |
| Modal / caixa de diálogo | 300-400ms |
| Transição de página | 400-600ms |
| Revelação dramática | 600-1200ms |
| Movimento ambiente | 2000-20000ms |

## Ajuste da duração à distância

50px=0.8x | 100px=1.0x | 200px=1.3x | 300px=1.5x | 400px=1.6x | Tela cheia=1.8-2.0x

## Entrada e saída
Entrada = base (100%). Saída = 65-75% da entrada.

## Feedback interativo

| Interação | Latência máxima |
|------------|-------------|
| Passar o ponteiro | <100ms |
| Pressionar/tocar | <150ms |
| Soltar/acomodar | 200-300ms |
| Tremor de erro | 300-400ms |
| Pressão prolongada | 500-800ms |
| Início do arraste | <50ms |

## Duração por personalidade

| Personalidade | Rápida | Padrão | Lenta |
|------------|-------|----------|------|
| Lúdica | 150ms | 250ms | 400ms |
| Premium | 350ms | 500ms | 800ms |
| Corporativa | 200ms | 300ms | 450ms |
| Enérgica | 100ms | 180ms | 300ms |

## Regras de curva por direção

Entrada=ease-out | Saída=ease-in | Na tela=ease-in-out | Ciclo=senoidal | Rotação/progresso=linear

## Curvas padrão do setor

| Nome | Bézier cúbica | Uso |
|------|-------------|-----|
| MD3 Standard | (0.2, 0, 0, 1) | Padrão na tela |
| MD3 Emphasized | (0.05, 0.7, 0.1, 1) | Entradas |
| MD3 Accelerate | (0.3, 0, 1, 1) | Saídas |
| MD3 Decelerate | (0, 0, 0, 1) | Ao entrar |
| Apple HIG | (0.25, 0.1, 0.25, 1) | Padrão do iOS |
| Apple Spring | stiffness:300 damping:20 | Interação |
| Interface ágil | (0.2, 0, 0, 1) | Rápido, decidido |
| Flutuação suave | (0.4, 0, 0.2, 1) | Ambiente |
| Acomodação com salto | (0.175, 0.885, 0.32, 1.275) | Lúdico |
| Encaixe elástico | (0.68, -0.55, 0.265, 1.55) | Dramático |

## Curvas por material

| Material | Fator de duração | Ultrapassagem do alvo |
|----------|---------------|-----------|
| Rígido (metal) | 1.2x | 0% |
| Elástico (borracha) | 0.8x | 15-25% |
| Fluido (água) | 1.5x | 5% |
| Papel (cartões) | 1.0x | 3-5% |
| Gás (fumaça) | 2.0x | 0% |
| Vidro | 0.9x | 0% |

## Parâmetros de mola

| Sensação | Rigidez | Amortecimento |
|------|-----------|---------|
| Muito rígida | 400+ | 25-30 |
| Padrão | 250-350 | 18-24 |
| Saltitante | 150-250 | 10-15 |
| Muito saltitante | 100-200 | 5-10 |
| Suave | 100-150 | 20-25 |

Amortecimento — <1.0=oscila, 1.0=acomodação mais rápida sem oscilação, >1.0=acomodação lenta.

## Padrões de escalonamento

| Padrão | Atraso | Limite |
|---------|------|--------|
| Microcascata | 20-40ms | <200ms |
| Padrão | 50-100ms | <400ms |
| Dramático | 100-200ms | <600ms |
| Onda | 30-60ms | <500ms |

Direção — de cima para baixo (listas) | da esquerda para a direita (horizontal) | do centro para fora (protagonista) | aleatória (orgânico) | inversa (saídas)

O atraso acumulado do escalonamento DEVE ficar abaixo de 500ms.

## Limite de ultrapassagem do alvo

| Contexto | Ultrapassagem do alvo |
|---------|-----------|
| Sucesso | 5-10% |
| Erro | 0% |
| Feedback | 2-5% |
| Comemoração | 15-25% |
| Premium | 0% |
