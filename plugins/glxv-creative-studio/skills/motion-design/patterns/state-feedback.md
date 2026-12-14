# Padrões de estado e feedback

## Pressão de botão

### Lúdica
- Ao pressionar, escala 0.95 (60ms, ease-out). Ao soltar, ultrapassagem até 1.05 (80ms). Acomodação em 1.0 (120ms, mola)
- Na camada secundária, a sombra diminui e cresce, a cor escurece e clareia. Total de ~260ms

### Premium
- Ao pressionar, escala 0.98 (80ms). Ao soltar, 1.0 (150ms, sem ultrapassar o alvo)
- A opacidade cai para 90% ao pressionar. Total de ~230ms

### Corporativa
- Ao pressionar, escala 0.97 (60ms). Ao soltar, 1.0 (100ms), com ultrapassagem de 0-2%
- O fundo escurece 10%. Total de ~160ms

## Estados ao passar o ponteiro

| Elemento | Efeito | Duração |
|---------|--------|----------|
| Botão | Escala de 1.02-1.05 | <100ms |
| Cartão | Escala de 1.01-1.02 + elevação da sombra | <100ms |
| Link | Mudança de cor + sublinhado | <100ms |
| Ícone | Escala de 1.1 + rotação de 2-5° | <100ms |
| Imagem | Escala de 1.03 (excedente oculto) | 150ms |

Entrada do ponteiro em <100ms e saída em 150-200ms (mais lenta = mais refinada).

## Interruptor / Alternância
- O seletor desliza (120-180ms, ease-in-out) enquanto a cor do trilho muda
- Leve compressão na direção do movimento
- Na personalidade lúdica, use um salto na chegada. Na premium, mantenha a suavidade sem ultrapassar o alvo

## Estado de sucesso

### Confirmação com marca de seleção
1. Escala do contêiner de 0.9→1.0 (200ms, ease-out-back, ultrapassagem de 5-10%)
2. Trace a marca de seleção (150ms, ease-out, atraso de 100ms)
3. Mude para verde (200ms) e acrescente brilho ambiente/partículas (300ms)
4. Total de 400-500ms

### Selo de confirmação
1. A escala do selo aumenta a partir de 0 (200ms, ease-out-back)
2. O texto aparece gradualmente (150ms, atraso de 50ms)
3. O fundo pulsa (300ms, curva senoidal)

### Pagamento concluído
1. Faça uma fusão do indicador giratório para a marca de seleção (200ms)
2. Trace a marca (200ms) e mude o contêiner para a cor de sucesso (200ms)
3. Mostre o texto gradualmente (200ms, atraso de 100ms) e, se desejar, confetes (300-500ms)

## Estado de erro

### Tremor de erro
- Oscilação horizontal de ±10-15px, 2-3 ciclos com amplitude decrescente
- ease-in-out, 300-400ms no total, tom vermelho, sem ultrapassar o alvo, com repouso na origem

### Validação junto ao campo
1. O texto de erro desliza para baixo e aparece gradualmente (200ms)
2. A borda fica vermelha (150ms) e o ícone aparece aumentando de escala (150ms, atraso de 50ms)
3. Opcionalmente, aplique um único tremor (200ms)

### Erro no envio de formulário
1. O botão volta ao normal (200ms)
2. A mensagem de erro entra deslizando (250ms)
3. Os campos afetados ganham destaque vermelho (150ms, intervalos de 30ms)
4. A página rola suavemente até o primeiro erro (300ms, ease-in-out)

## Estados de carregamento

### Indicador giratório
- Giro contínuo de 360°, linear, 1000-1500ms/volta, com pulsação respiratória opcional (2-3s)

### Estrutura provisória
- Varredura de gradiente da esquerda para a direita, 1500-2000ms, opacidade de 10-20% na base e 30-40% no pico

### Barra de progresso
- Largura/transformação, ease-in-out. Opcionalmente, marque etapas com cores e adicione cintilação

### Indeterminado
- Posição/largura oscilante, 1500-2500ms, ease-in-out, movimento contínuo e nunca frenético

## Estado de aviso
1. Borda amarela/âmbar (150ms)
2. O ícone de aviso aparece aumentando de escala (150ms, leve ultrapassagem do alvo)
3. O ícone pode pulsar (2-3s, curva senoidal). O texto aparece gradualmente (200ms, atraso de 50ms)

## Desativado / Ativado

- **Desativação** — Opacidade até 50-60% (200ms) e escala opcional até 98%
- **Ativação** — Opacidade até 100% (200ms) e pulso de escala opcional de 98%→100%

## Estados de foco
- Anel de foco — escala 95%→100% + opacidade (150ms)
- Cartão em foco — escala 1.01, aumento da sombra (150ms)
- Foco na navegação por Tab — <100ms, deve funcionar com movimento reduzido (reduced-motion)
