# Personalidade do movimento

## Quatro arquétipos

### Lúdica

| Parâmetro | Valor |
|-----------|-------|
| Duração | 150-300ms |
| Curva | ease-out-back / molas com bastante oscilação |
| Ultrapassagem do alvo | 10-20% |
| Trajetórias | Arcos e curvas, nunca retas |
| Compressão e alongamento | Sim, nos impactos |

Assinatura — acomodação com saltos, compressão e alongamento ao pressionar, oscilação na rotação, toques de cores vivas e intervalos variados no escalonamento.
Use em aplicativos infantis, jogos casuais, redes sociais, comemorações, apresentações iniciais e ferramentas criativas.

### Premium / Luxuosa

| Parâmetro | Valor |
|-----------|-------|
| Duração | 350-600ms |
| Curva | cubic-bezier(0.4, 0, 0.2, 1) |
| Ultrapassagem do alvo | 0% |
| Trajetórias | Curvas suaves, paralaxe sutil |
| Compressão e alongamento | Nunca |

Assinatura — transições lentas de opacidade, escala sutil (98%→100%), pausas generosas, mínimo de propriedades (opacidade + uma) e extrema suavidade.
Use em moda, finanças, marcas de luxo, SaaS premium, portfólios e conteúdo editorial.

### Corporativa / Profissional

| Parâmetro | Valor |
|-----------|-------|
| Duração | 200-400ms |
| Curva | cubic-bezier(0.2, 0, 0, 1) |
| Ultrapassagem do alvo | 0-3% |
| Trajetórias | Predominantemente retas, pequenos arcos para dar ênfase |
| Compressão e alongamento | Não |

Assinatura — ritmo consistente, transições claras de estado, movimento funcional, padrões previsíveis e escalonamento uniforme.
Use em empresas, painéis, ferramentas de negócios, administração, saúde e serviços bancários.

### Enérgica / Dinâmica

| Parâmetro | Valor |
|-----------|-------|
| Duração | 100-250ms |
| Curva | ease-out-expo / elástica |
| Ultrapassagem do alvo | 15-30% |
| Trajetórias | Arcos dramáticos, grandes deslocamentos, diagonais |
| Compressão e alongamento | Sim, com exagero |

Assinatura — grandes mudanças de escala (50-150%), transições rápidas de cor, explosões de partículas, escalonamento acelerado e entradas marcantes pelas bordas.
Use em jogos, esportes, música, eventos, marketing e aplicativos de exercícios físicos.

## Correspondência por palavras-chave

| Palavras-chave | Arquétipo |
|----------|-----------|
| divertido, fantasioso, saltitante, fofo, amigável | Lúdica |
| elegante, minimalista, luxuoso, sofisticado | Premium |
| limpo, profissional, empresarial, painel | Corporativa |
| dinâmico, enérgico, ousado, empolgante | Enérgica |
| (sem especificação) + interface | Corporativa (padrão) |
| (sem especificação) + ilustração | Lúdica (padrão) |

## Identidade de movimento da marca

Defina três constantes para tornar o movimento reconhecível.

### 1. Curva característica (80% das animações)
Lúdica — ease-out-back | Premium — (0.4,0,0.2,1) | Corporativa — (0.2,0,0,1) | Enérgica — ease-out-expo

### 2. Conjunto de durações

| Faixa | Lúdica | Premium | Corporativa | Enérgica |
|------|---------|---------|-----------|-----------|
| Rápida | 150ms | 350ms | 200ms | 100ms |
| Padrão | 250ms | 500ms | 300ms | 180ms |
| Lenta | 400ms | 800ms | 450ms | 300ms |

### 3. Padrão de entrada
Lúdica — salto de baixo para cima | Premium — aparecimento gradual lento + escala 98%→100% | Corporativa — deslizamento para a direita + opacidade | Enérgica — entrada súbita pela borda + ultrapassagem do alvo

## Combinação de arquétipos
- Use o arquétipo principal em 90% dos casos. Em momentos específicos, incorpore traços de outro
- Faça mudanças graduais de personalidade, sem saltos
- Exemplo — um painel corporativo incorpora a personalidade lúdica apenas no estado de sucesso
