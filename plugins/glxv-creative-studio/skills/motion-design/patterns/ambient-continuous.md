# Padrões de movimento ambiente e contínuo

Use uma amplitude ambiente de 10-20% do movimento principal. Nunca dispute a atenção.

## Respiração / Pulsação

- Oscilação de escala de 0.98-1.02, ease-in-out senoidal, 2000-4000ms/ciclo
- Alternativa — oscilação de opacidade de 0.7-1.0

| Contexto | Faixa de escala | Duração | Faixa de opacidade |
|---------|-----------|----------|--------------|
| Indicador ativo | 0.95-1.05 | 2000ms | 0.6-1.0 |
| Espera/repouso | 0.98-1.02 | 3000ms | 0.8-1.0 |
| Elemento de fundo | 0.99-1.01 | 4000ms | 0.9-1.0 |
| Destaque da chamada à ação (CTA) | 0.97-1.03 | 2500ms | 0.7-1.0 |

Pulsações que variam a escala além de ±5% passam a exigir atenção.

## Flutuação / Suspensão

- Posição em Y de ±5-15px, ease-in-out senoidal, 3000-5000ms/ciclo
- Opcionalmente, aplique uma leve rotação de ±2-3° com defasagem de 30% do ciclo de posição

**Flutuação em camadas** (com vários elementos, durações diferentes evitam a sincronização)
- Elemento 1 — 4000ms, ±10px
- Elemento 2 — 5500ms, ±8px (defasagem de 30%)
- Elemento 3 — 3500ms, ±12px (defasagem de 60%)

## Deslocamento de gradiente

- Varie background-position ou o ângulo do gradiente
- Duração de 8000-20000ms/ciclo e variação de ±10-20% na posição ou ±15° no ângulo
- Use curva linear ou senoidal. O movimento deve ser imperceptível à primeira vista

## Paralaxe

| Camada | Velocidade relativa | Conteúdo |
|-------|------------|---------|
| Primeiro plano | 1.0x | Interações, texto |
| Plano intermediário | 0.5x | Decoração, cartões |
| Plano de fundo | 0.2x | Padrões, cenário |
| Fundo distante | 0.1x | Textura, atmosfera |

**Por rolagem** — Deslocamento total <100px. Evite em celulares e nunca aplique paralaxe a texto
**Pelo mouse** — Primeiro plano de 10-20px no máximo, fundo de 5-10px no sentido oposto, interpolação de 100-200ms

## Rotação contínua

- Indicadores giratórios com interpolação linear e 1000-2000ms/volta

| Variante | Velocidade | Aplicação |
|---------|-------|----------|
| Giro lento | 10-30s/volta | Decoração de fundo |
| Engrenagem | 3-5s/volta | Técnica/mecânica |
| Orbital | 5-15s/volta | Tema espacial/científico |
| Oscilação | 2-4s/ciclo, senoidal | Repouso lúdico |

## Cintilação / Brilho

- Varredura de gradiente da esquerda para a direita, 1500-2500ms/varredura
- Pausa de 2000-5000ms entre varreduras
- Gradiente de opacidade de 0%→30%→0%
- Use em estruturas provisórias de carregamento, detalhes premium e selos de “novo”

## Partículas no ambiente

### Neve/Queda — 10-20 elementos, 20-60px/s para baixo, deriva de ±10-20px, 3-8px, opacidade de 30-70%
### Poeira/Partículas suspensas — 5-10 elementos, 10-30px/s em direções variadas, 2-5px, opacidade de 20-50%
### Faíscas/Estrelas — 8-15 elementos, pulso de opacidade 0→100%→0, 500-1500ms/brilho, escalonamento aleatório

**Desempenho** — Mantenha menos de 20 elementos ambientes, use apenas transform+opacity e prefira poucos elementos grandes a muitos pequenos

## Combinação de camadas ambientes

| Camada | Tipo | Exemplo |
|-------|------|---------|
| Plano de fundo | Deslocamento de gradiente ou paralaxe | Mudança lenta de temperatura de cor |
| Plano intermediário | Flutuação ou partículas | Elementos flutuando suavemente |
| Primeiro plano | Respiração ou cintilação | Pulsação sutil no conteúdo |

O conjunto dos movimentos ambientes deve ter no máximo 20% da energia visual do movimento principal.
