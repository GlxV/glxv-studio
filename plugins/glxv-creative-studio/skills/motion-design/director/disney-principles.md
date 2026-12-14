# Os 12 princípios da Disney adaptados às interfaces

## 1. Compressão e alongamento

- Na compressão, use escala ~[1.2, 0.8]. No alongamento, ~[0.85, 1.15]
- Reserve 2-4 quadros (30-65ms) para o impacto e 4-8 quadros (65-130ms) para a recuperação
- Preserve o volume. Largura +20% → redução proporcional da altura
- Omita em marcas premium ou de luxo

## 2. Antecipação

- Antes da ação, faça um pequeno movimento na direção oposta à principal
- Duração de 100-200ms e amplitude de 10-20% da ação principal
- Reduza a escala do botão em 3% antes de expandi-lo. Afaste o cartão 5-10px primeiro
- Omita no microfeedback (<150ms)

## 3. Encenação

- Reduza a opacidade dos elementos de apoio para 40-60% e, se desejar, aplique desfoque de 2-4px
- O protagonista entra 100-200ms após os elementos de apoio
- Uma ação principal por batida

## 4. Animação direta e pose a pose

| Abordagem | Sensação | Melhor aplicação |
|----------|------|----------|
| Direta | Fluida, espontânea | Partículas, movimento ambiente, arte generativa |
| Pose a pose | Planejada, controlada | Transições de interface, mudanças de estado |

## 5. Continuidade e sobreposição de ações

- Atrase o elemento filho em 50-150ms em relação ao pai
- Defase em 100-200ms as paradas dos elementos que seguem o principal
- Use curvas de mola nas partes que vêm atrás (menor rigidez = maior defasagem)

## 6. Aceleração e desaceleração graduais

| Contexto | Curva | Motivo |
|---------|--------|-----|
| Entrada | ease-out | Chegada suave |
| Saída | ease-in | Partida rápida |
| Na tela | ease-in-out | Percurso suave |
| Ciclo ambiente | ease-in-out senoidal | Sem emendas |

**NUNCA** use interpolação linear para deslocamentos espaciais. Reserve-a para rotação, barras de progresso e temporizadores.

## 7. Arcos

- Acrescente um deslocamento perpendicular de 10-20px no ponto médio da trajetória
- Use um desvio sutil (5px) no estilo corporativo e acentuado (20px+) no lúdico
- Interfaces mecânicas podem usar trajetórias retas de propósito

## 8. Ação secundária

- Use 30-50% da amplitude da ação principal e comece 50-100ms depois dela
- Use uma curva diferente da principal
- Exemplos — cartão entra → sombra cresce. Botão pressionado → ondulação se expande

## 9. Ritmo

| Peso/Clima | Duração |
|-------------|----------|
| Pesado (modais, páginas) | 400-800ms |
| Leve (dicas de ferramenta, interruptores) | 100-250ms |
| Triste/sério | 600ms+ |
| Alegre/leve | 200-400ms |
| Urgente | 100-200ms |

Mantenha a assimetria entre entrada e saída, com entradas 30-50% mais longas que as saídas.

## 10. Exagero

| Personalidade | Exagero |
|-------------|-------------|
| Lúdica | 15-25% |
| Enérgica | 20-30% |
| Corporativa | 0-5% |
| Premium | 0% |

- Na escala, ultrapasse o alvo em 10-30%. Na rotação, use ±5-15°

## 11. Desenho sólido

- Mantenha proporções consistentes entre quadros-chave
- Combine escala e rotação para dar profundidade
- Faça a sombra corresponder à fonte de luz implícita

## 12. Apelo visual

- Prefira curvas suaves a ângulos agudos e adote um ritmo agradável
- Mantenha a mesma personalidade em todos os elementos
- Movimentos aos trancos, ritmo inconsistente, paradas abruptas e animação uniforme prejudicam o apelo visual

## Combinação de princípios

| Receita | Princípios usados |
|--------|----------------|
| Pressão de botão | Antecipação + Compressão/Alongamento + Continuidade + Ação secundária + Ritmo |
| Entrada de cartão | Antecipação + Arcos + Aceleração/Desaceleração graduais + Continuidade + Encenação |
| Comemoração de sucesso | Exagero + Ação secundária + Ritmo + Compressão/Alongamento + Apelo visual |
| Tremor de erro | Ritmo + Aceleração/Desaceleração graduais + Encenação (sem exagero) |
| Indicador giratório de carregamento | Ritmo + Aceleração/Desaceleração graduais + Apelo visual |
