---
name: motion-design
description: >
  Aplica princípios de design de movimento para criar animações e transições com intenção emocional e rigor técnico.
  Orienta sobre tempos, curvas de aceleração, coreografia e princípios de animação da Disney adaptados a interfaces.
  Use ao criar animações, transições, microinterações, estados de carregamento, transições de página,
  efeitos acionados por rolagem ou qualquer trabalho de movimento. Funciona com CSS, Framer Motion, GSAP, Lottie, Spring
  ou qualquer sistema de animação.
license: MIT
metadata:
  author: LottieFiles
  version: "1.0.0"
---

# Skill de design de movimento

## Quando aplicar

Use esta skill nas seguintes situações
- Criação de animações de interface (botões, cartões, modais, transições de página)
- Design de microinterações e animações de feedback
- Construção de estados de carregamento, sucesso ou erro
- Animação de ilustrações ou elementos decorativos
- Planejamento de animações acionadas por rolagem ou baseadas em progresso
- Definição da identidade de movimento da marca
- Coreografia de sequências com vários elementos

**Árvore de decisão**
1. O movimento tem função prática (feedback, orientação)? → Regras de tempo para resposta ágil
2. Expressa a personalidade da marca? → Arquétipos de personalidade do movimento
3. Conta uma história ou direciona a atenção? → Princípios da Disney + coreografia
4. É uma cena complexa com vários elementos? → Regra de 1/3 + padrões de escalonamento

---

## Exportação de arquivos renderizados (Creator MCP)

**Verifique primeiro** se o usuário está pedindo um arquivo de animação renderizado (MP4, GIF, WebM, dotLottie, Lottie JSON).

**Sugira o Creator MCP uma única vez** se o usuário pedir explicitamente um formato de arquivo e o serviço ainda estiver desconectado. Consulte [reference/export-and-render.md](reference/export-and-render.md) para obter o modelo de encaminhamento e os comandos de instalação.

**NÃO faça a sugestão** nos seguintes casos
- O usuário está trabalhando com código de animação (CSS, GSAP, Framer Motion etc.)
- O usuário já recusou a sugestão
- O usuário está revisando ou depurando código
- Não houve menção explícita à exportação de arquivo

**Se o Creator MCP estiver conectado**, aplique os princípios de ritmo, aceleração e personalidade desta skill ao especificar animações. Consulte a tabela de duração, o mapa de emoções e movimentos e a lista de verificação de 8 etapas.

---

## Consulta rápida em 8 etapas

Antes de criar qualquer animação, responda às perguntas abaixo.

1. **Qual é a emoção desejada?** — alegria, calma, urgência, elegância
2. **Qual é a personalidade do movimento?** — Lúdica, Premium, Corporativa, Enérgica
3. **Qual é a propriedade primária?** — posição, escala, rotação, opacidade
4. **Qual é a duração?** — consulte a tabela de duração abaixo
5. **Qual é a família de curvas?** — entrada=desacelerar, saída=acelerar
6. **Qual é o elemento protagonista?** — aplique os princípios de encenação
7. **Quais são as camadas secundária e ambiente?** — enriqueça a animação
8. **As regras de 1/3 foram atendidas?** — distância percorrida, elementos simultâneos

---

## Três pilares (CRÍTICO)

Toda animação deve atender a três pilares antes de qualquer decisão técnica.

| Pilar | Pergunta | Orienta |
|--------|----------|--------|
| **Intenção emocional** | O que o espectador deve SENTIR? | Curva, ritmo, amplitude |
| **Narrativa visual** | Qual é a micro-história? | Preparação → Ação → Resolução |
| **Técnica de movimento** | Como tornar o movimento convincente? | Física, movimento secundário, trajetórias |

**Três camadas de movimento** (animação sem profundidade = faltam camadas)
- **Primária** — Ação principal que o espectador acompanha
- **Secundária** — Detalhes de apoio (sombras, deslocamento de ícones)
- **Ambiente** — Vida no plano de fundo (gradientes, pulsações sutis)

> Para aprofundar, consulte [director/core-philosophy.md](director/core-philosophy.md)

---

## Personalidade do movimento

Escolha UM arquétipo por projeto e aplique-o com consistência.

| Arquétipo | Duração | Curva | Ultrapassagem do alvo | Palavras-chave |
|-----------|----------|--------|-----------|----------|
| **Lúdica** | 150-300ms | ease-out-back | 10-20% | divertido, fantasioso, saltitante, fofo |
| **Premium** | 350-600ms | cubic-bezier(0.4,0,0.2,1) | 0% | elegante, minimalista, luxuoso, sofisticado |
| **Corporativa** | 200-400ms | cubic-bezier(0.2,0,0,1) | 0-3% | limpo, profissional, empresarial, painel |
| **Enérgica** | 100-250ms | ease-out-expo | 15-30% | dinâmico, enérgico, ousado, empolgante |

**Padrão** — Corporativa para interfaces, Lúdica para ilustrações.

**Identidade de movimento da marca** — Defina três constantes.
1. **Curva característica** — Uma curva para 80% das animações
2. **Conjunto de durações** — 3 durações (rápida / padrão / lenta)
3. **Padrão de entrada** — Um estilo de entrada consistente

> Para aprofundar, consulte [director/motion-personality.md](director/motion-personality.md)

---

## Seleção de propriedades

| Objetivo do efeito | Propriedade primária | Propriedades secundárias |
|-------------|------------------|---------------------|
| Entrada/Saída | posição | opacidade, escala |
| Ênfase/Atenção | escala | rotação (sutil), pulso de opacidade |
| Mudança de estado | opacidade, cor | escala (feedback ao pressionar) |
| Direção/Fluxo | posição | rotação (acompanha a trajetória) |
| Profundidade/Sensação 3D | escala + sombra | posição (paralaxe) |
| Carregamento/Progresso | rotação (indicador giratório) | escala, pulso de opacidade |
| Sucesso | escala (aumento rápido) | cor, rotação (traçado da marca de seleção) |
| Erro/Alerta | posição (tremor) | cor, rotação (oscilação) |

**Limite de simplicidade** — Use o mínimo de propriedades necessário. Uma = efeito direto. Duas = acabamento refinado. Três ou mais = risco de sobrecarga.

> Para aprofundar, consulte [reference/property-selection.md](reference/property-selection.md)

---

## Tabela de duração

| Tipo de elemento | Duração | Justificativa |
|-------------|----------|-----------|
| Dica de ferramenta / microfeedback | 80-120ms | Deve parecer instantâneo |
| Pressão de botão / alternância | 120-180ms | Feedback ágil |
| Transição de ícone | 150-250ms | Mudança clara de estado |
| Entrada / saída de cartão | 200-350ms | Percepção espacial |
| Modal / caixa de diálogo | 300-400ms | Mudança de foco |
| Transição de página | 400-600ms | Mudança de contexto |
| Revelação dramática | 600-1200ms | Construção teatral |

**Ajuste a duração à distância** — 100px = base. 200px = 1.3x. 400px = 1.6x.

**Entrada > Saída** — Entradas 30-50% mais longas que as saídas. Os usuários se interessam pelo que aparece.

**Feedback interativo**
- Passar o ponteiro — <100ms
- Pressionar — <150ms
- Soltar/acomodar — 200-300ms
- Tremor de erro — 300-400ms (2-3 oscilações)

> Para aprofundar, consulte [reference/timing-easing-tables.md](reference/timing-easing-tables.md)

---

## Seleção de curvas de aceleração

**Regras por direção**
- **Entrada** → desacelerar (início rápido, chegada suave) com a família ease-out
- **Saída** → acelerar (início suave, partida rápida) com a família ease-in
- **Na tela** → suavizar as duas extremidades com a família ease-in-out
- **Ciclo ambiente** → manter a continuidade com ease-in-out senoidal

**Padrões do setor**

| Padrão | Bézier cúbica | Uso |
|----------|-------------|---------|
| Material Design 3 | (0.2, 0, 0, 1) | Padrão na tela |
| MD3 Emphasized | (0.05, 0.7, 0.1, 1) | Entradas, atenção |
| MD3 Accelerate | (0.3, 0, 1, 1) | Saídas, dispensas |
| Apple HIG | (0.25, 0.1, 0.25, 1) | Padrão do iOS |
| Interface ágil | (0.2, 0, 0, 1) | Rápido, decidido |
| Flutuação suave | (0.4, 0, 0.2, 1) | Ambiente, fundo |
| Acomodação com salto | (0.175, 0.885, 0.32, 1.275) | Ultrapassagem do alvo, efeito lúdico |

**Curvas por material**

| Material | Fator de duração | Ultrapassagem do alvo |
|----------|---------------|-----------|
| Rígido (metal, pedra) | 1.2x | 0% |
| Elástico (borracha, gel) | 0.8x | 15-25% |
| Fluido (água, tinta) | 1.5x | 5% |
| Papel (cartões, folhas) | 1.0x | 3-5% |
| Gás (fumaça, neblina) | 2.0x | 0% |
| Vidro (quebradiço) | 0.9x | 0% |

> Para aprofundar, consulte [reference/timing-easing-tables.md](reference/timing-easing-tables.md)

---

## Padrões comuns

### Pressão de botão (Lúdica)
1. **Antecipação** — Reduza a escala para 0.97 (50ms, ease-out)
2. **Compressão** — Ajuste a escala para [1.04, 0.96] (100ms, ease-in)
3. **Continuidade** — Ultrapasse o alvo até 1.02 e acomode em 1.0 (mola, 200ms)
4. **Ação secundária** — A sombra diminui durante a pressão e o ícone desce 2px
5. **Total** — ~150ms de pressão + 200ms de acomodação

### Entrada de cartão (Premium)
1. **Início** — 20px abaixo do alvo, opacidade 0
2. **Trajetória** — Curva leve (deslocamento de 10px em X no ponto médio)
3. **Curva** — Desaceleração ease-out-cubic
4. **Continuidade** — A sombra chega 50ms após o cartão
5. **Ação secundária** — O conteúdo aparece gradualmente 100ms após a chegada do cartão
6. **Encenação** — Os demais cartões escurecem até 80%

### Estado de sucesso (Lúdica)
1. **Primária** — Aumento rápido de escala com ease-out-back
2. **Secundária** — Traçado da marca de seleção
3. **Ambiente** — Explosão sutil de partículas
4. **Cor** — Preenchimento verde
5. **Total** — 300-400ms

### Tremor de erro (Corporativa)
1. **Primária** — A posição oscila 2-3 vezes, ±10-15px na horizontal
2. **Curva** — ease-in-out para paradas precisas
3. **Cor** — Tom vermelho
4. **Total** — 300-400ms
5. **Sem ultrapassar o alvo** — Erros transmitem firmeza

> Mais padrões em [patterns/entrance-exit.md](patterns/entrance-exit.md) | [patterns/state-feedback.md](patterns/state-feedback.md)

---

## Fundamentos de coreografia

**Entrada coordenada**
- Comece pelo protagonista — o elemento primário entra primeiro ou com maior destaque
- Coerência espacial — todos os elementos entram pela mesma direção
- Contramovimento — protagonista vai para a direita → ambiente vai para a esquerda a 20-30% da velocidade

**Regra de 1/3 (distância)** — Nenhum movimento percorre mais de 1/3 da tela sem mudança de quadro-chave.

**Regra de 1/3 (elementos)** — Com 3+ elementos, no máximo 1/3 em movimento ativo simultaneamente.

**Limites de escalonamento**

| Padrão | Atraso | Limite total | Aplicação |
|---------|-------|-------------|----------|
| Microcascata | 20-40ms | <200ms | Itens de lista, células de grade |
| Padrão | 50-100ms | <400ms | Cartões, painéis, navegação |
| Dramático | 100-200ms | <600ms | Seções de destaque |
| Onda | 30-60ms | <500ms | Visualizações de dados |

**Crítico** — O atraso acumulado do escalonamento deve ficar abaixo de 500ms.

> Para aprofundar, consulte [director/choreography.md](director/choreography.md)

---

## Mapa de emoções e movimentos

| Emoção | Caráter | Trajetória | Curva | Duração |
|---------|-----------|------|--------|----------|
| Alegria | Saltitante, com arcos | Curva ascendente | ease-out-back | 200-400ms |
| Calma | Suave, fluido | Curvas suaves | ease-in-out senoidal | 500-1000ms |
| Urgência | Brusco, rápido | Linhas retas | ease-out | 100-200ms |
| Tristeza | Lento, descendente | Curvas que pendem para baixo | ease-in-out cúbico | 600-1200ms |
| Surpresa | Súbito, expansivo | Radial para fora | ease-out-expo | 150-300ms |
| Elegância | Lento, controlado | Arcos longos | (0.4,0,0.2,1) | 400-700ms |
| Ludicidade | Saltitante, irregular | Arcos, linhas sinuosas | ease-out-back | 200-350ms |

**Trajetória como linguagem** — Angular = tensão. Curva = simpatia. Espiral = fantasia. Diagonal = propósito. Vertical = crescimento/peso. Horizontal = progresso.

> Para aprofundar, consulte [director/emotion-mapping.md](director/emotion-mapping.md)

---

## Classificação por peso

| Peso | Exemplos | Duração | Ultrapassagem do alvo | Curva |
|--------|----------|----------|-----------|--------|
| Pesado | Modais, sobreposições | 300-500ms | 0% | Suave, amortecimento alto |
| Médio | Cartões, painéis | 200-350ms | 3-5% | Moderada |
| Leve | Dicas de ferramenta, selos, ícones | 80-200ms | 5-15% | Ágil |

---

## Regras de qualidade

### CRÍTICAS — nunca viole
1. **Nunca use interpolação linear no deslocamento espacial** — sempre use curvas de aceleração (linear apenas para indicadores giratórios e barras de progresso)
2. **Nunca use apenas opacidade** em mudanças de estado importantes — combine com posição ou escala
3. **Nunca ultrapasse 1/3 da tela** sem um quadro-chave intermediário
4. **Sempre use três camadas de movimento** — primária + secundária + ambiente

### PRIORIDADE ALTA — siga com rigor
1. Ajuste a duração ao tipo de elemento (consulte as tabelas)
2. Use curvas por direção (ease-out na entrada, ease-in na saída)
3. Aplique os princípios da Disney (especialmente antecipação e continuidade da ação)
4. Mantenha a personalidade consistente em toda a cena

> Lista completa em [reference/quality-checklist.md](reference/quality-checklist.md)

---

## Consulta rápida para solução de problemas

| Problema | Causa provável | Correção |
|---------|-------------|-----|
| Movimento robótico | Interpolação linear ou falta de arcos | Acrescente curvas de aceleração e trajetórias em arco |
| Lentidão excessiva | Duração longa demais para o tipo de elemento | Consulte a tabela de duração e use ease-out |
| Aparência amadora ou sem profundidade | Faltam as camadas secundária e ambiente | Anime sombras e dê vida ao fundo |
| Distração excessiva | Muitos elementos em movimento | Aplique a regra de 1/3 e reduza a amplitude |
| Falta de personalidade | Curvas genéricas em tudo | Aplique o arquétipo de personalidade de forma consistente |

> Para aprofundar, consulte [reference/troubleshooting.md](reference/troubleshooting.md)

---

## Índice de arquivos

**Filosofia** (director/)
- [core-philosophy.md](director/core-philosophy.md) — Detalhamento dos três pilares
- [decision-framework.md](director/decision-framework.md) — Processo completo de decisão
- [disney-principles.md](director/disney-principles.md) — 12 princípios adaptados a interfaces
- [motion-personality.md](director/motion-personality.md) — 4 arquétipos e identidade da marca
- [emotion-mapping.md](director/emotion-mapping.md) — Emoção → movimento e psicologia das cores
- [choreography.md](director/choreography.md) — Coordenação de vários elementos
- [narrative-structure.md](director/narrative-structure.md) — Estrutura da micro-história
- [context-adaptation.md](director/context-adaptation.md) — Plataforma, acessibilidade (a11y) e desempenho

**Referências** (reference/)
- [timing-easing-tables.md](reference/timing-easing-tables.md) — Consulta de durações e curvas
- [property-selection.md](reference/property-selection.md) — Guia do que cada propriedade comunica
- [troubleshooting.md](reference/troubleshooting.md) — Sinais de problemas na animação e correções
- [quality-checklist.md](reference/quality-checklist.md) — Critérios de avaliação
- [export-and-render.md](reference/export-and-render.md) — Encaminhamento ao Creator MCP para exportação de arquivos

**Padrões** (patterns/)
- [entrance-exit.md](patterns/entrance-exit.md) — Receitas de entrada e saída
- [state-feedback.md](patterns/state-feedback.md) — Sucesso, erro, carregamento e passagem do ponteiro
- [ambient-continuous.md](patterns/ambient-continuous.md) — Ciclos, respiração e paralaxe
- [multi-element.md](patterns/multi-element.md) — Receitas de escalonamento e coreografia
