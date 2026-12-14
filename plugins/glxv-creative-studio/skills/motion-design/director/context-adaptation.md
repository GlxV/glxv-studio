# Adaptação ao contexto

## Ajuste por plataforma

| Plataforma | Fator de duração | Complexidade | Física |
|----------|------------------|------------|---------|
| Computador | 1.0x (base) | Completa | Todos os tipos |
| Tablet | 0.9x | Padrão | Maioria dos tipos |
| Celular | 0.8x | Reduzida (1-2 propriedades) | Apenas respostas rápidas |
| Relógio | 0.6x | Mínima (1 propriedade) | Nenhuma |
| TV/Quiosque | 1.3x | Completa | Todos os tipos |

**Regras para celulares** — Prefira opacity + transform, responda ao toque em <100ms, reduza em 30% o limite de atraso acumulado e evite paralaxe
**Possibilidades no computador** — Estados ao passar o ponteiro, rastreamento do cursor, escalonamento em várias colunas, coreografia espacial

## Acessibilidade

### prefers-reduced-motion

| Movimento original | Alternativa reduzida |
|----------------|-------------------|
| Entrada deslizante | Apenas transição de opacidade |
| Salto/mola | Mudança instantânea ou ease-out simples |
| Paralaxe | Posição estática |
| Reprodução automática | Em pausa até o usuário iniciar |
| Coreografia complexa | Uma única transição de opacidade |
| Movimento ambiente contínuo | Imagem estática ou pulsação sutil de opacidade |

Para reduzir o movimento, elimine o deslocamento espacial, mantenha a opacidade, remova as curvas de mola, reduza a duração em pelo menos 50% e nunca inicie ciclos automaticamente.

### Estímulos vestibulares (evite ou ofereça alternativas)
- Zoom amplo e transições de posição em tela cheia
- Elementos giratórios >100px, paralaxe com mais de 2 camadas, mudanças rápidas de direção

### Acessibilidade cognitiva
- A mesma interação sempre produz a mesma animação
- Ofereça controles de pausa para animações de mais de 5 segundos
- Evite transmitir informações críticas apenas pelo movimento

## Limites de desempenho

| Nível | Propriedades | Máximo de elementos |
|------|-----------|-------------|
| Ideal | transform, opacity | Ilimitado (GPU) |
| Bom | + color, clip-path | 10-15 |
| Aceitável | + width, height, margin | 5-8 |
| Evite | box-shadow, border-radius, filter | 1-3 |

- Busque 60fps (16.67ms/quadro) e reserve <10ms/quadro para a lógica de animação
- Use will-change com moderação e mantenha menos de 20 elementos animados por área visível
- Escalonar as animações reduz o pico de carga em relação à execução simultânea
- Como alternativa, 30fps são aceitáveis para o movimento ambiente

## Adaptação por tipo de conteúdo

| Tipo de conteúdo | Personalidade | Duração | Densidade de movimento |
|-------------|-------------|----------|---------------|
| Finanças | Corporativa/Premium | 250-500ms | Baixa |
| Redes sociais | Lúdica | 150-300ms | Média |
| SaaS empresarial | Corporativa | 200-400ms | Baixa |
| Jogos | Enérgica | 100-250ms | Alta |
| Saúde | Corporativa/Calma | 300-600ms | Muito baixa |
| Comércio eletrônico | Variável | 200-400ms | Média |
| Editorial | Premium | 350-600ms | Baixa |
| Aplicativos infantis | Lúdica | 150-300ms | Alta |

## Movimento responsivo

| Largura do contêiner | Deslocamento máximo | Duração |
|----------------|-----------------|----------|
| <400px | 20% da largura | 0.8x |
| 400-800px | 25% da largura | 1.0x |
| 800-1200px | 20% da largura | 1.0x |
| >1200px | 15% da largura | 1.1x |

- Área visível pequena — sequência de um elemento por vez
- Média — escalonamento padrão, 2-3 colunas
- Grande — coreografia completa, escalonamento do centro para fora, paralaxe

## Modo escuro
- Reduza a intensidade do movimento em 10-20% (elementos claros sobre fundo escuro têm mais impacto)
- Suavize o movimento ambiente e escolha os valores de opacidade com cuidado
- Evite flashes de branco puro
