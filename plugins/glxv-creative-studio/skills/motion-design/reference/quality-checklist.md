# Lista de verificação de qualidade

## Qualidade visual
- [ ] Elementos >40px para movimento e >100px para detalhes
- [ ] Legível em velocidade normal, sem câmera lenta
- [ ] Camadas primária, secundária e ambiente bem definidas
- [ ] Contramovimento para equilibrar quando necessário
- [ ] Arcos naturais (salvo movimento mecânico intencional)
- [ ] Regra de 1/3 (distância) — nenhum movimento ininterrupto acima de 1/3 do contêiner
- [ ] Regra de 1/3 (densidade) — no máximo 1/3 dos elementos ativos ao mesmo tempo

## Qualidade técnica
- [ ] Sem interpolação linear no deslocamento espacial
- [ ] Duração de acordo com a tabela por tipo de elemento
- [ ] Entradas com ease-out e saídas com ease-in
- [ ] Duração proporcional à distância
- [ ] Duração da entrada >= duração da saída
- [ ] Mudanças de estado importantes usam mais que opacidade
- [ ] Atraso acumulado do escalonamento <500ms
- [ ] Continuidade com defasagem de 50-150ms nos elementos filhos

## Qualidade emocional
- [ ] Emoção desejada identificada antes das propriedades
- [ ] Arquétipo de personalidade alinhado à marca
- [ ] Estrutura de preparação → ação → resolução
- [ ] Intensidade proporcional à importância da interação
- [ ] Consistência entre ocorrências da mesma interação e do mesmo movimento
- [ ] Continua adequado na 100ª visualização

## Desempenho
- [ ] Movimento principal usa transform + opacity
- [ ] Menos de 20 elementos animados por área visível
- [ ] Nenhuma propriedade que provoque recálculo de layout é animada
- [ ] Elementos animados com início escalonado
- [ ] Mantém 60fps (30fps aceitáveis para o movimento ambiente)

## Acessibilidade
- [ ] Alternativa disponível para prefers-reduced-motion
- [ ] Todo estímulo vestibular tem alternativa
- [ ] Mesma interação = mesma animação
- [ ] Informações críticas também são transmitidas por outros meios além do movimento
- [ ] É possível pausar animações de mais de 5s

## Níveis de gravidade

### CRÍTICA
- Interpolação linear no deslocamento espacial
- Apenas opacidade para estados importantes
- Violação da regra de 1/3 da tela
- Ausência da camada primária
- Atraso acumulado >500ms
- Animação de propriedade de layout que causa travamentos

### ALTA
- Ausência da camada secundária
- Duração incompatível com o tipo de elemento
- Curva inadequada à direção
- Personalidade inconsistente
- Falta de continuidade da ação
- Falta de alternativa com movimento reduzido

### MÉDIA
- Ausência da camada ambiente
- Ausência de fase de antecipação
- Ultrapassagem do alvo inadequada
- Arcos que poderiam ser melhores
- Ausência de contramovimento
