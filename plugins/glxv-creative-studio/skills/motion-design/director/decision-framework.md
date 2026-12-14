# Processo de decisão

## Perguntas iniciais

### 1. Qual é o objetivo?

| Objetivo | Abordagem | Prioridade |
|---------|----------|----------|
| Chamar a atenção | Escala, cor, pulsação | Capacidade de resposta |
| Orientar a sequência | Escalonamento, fluxo direcional | Clareza |
| Dar feedback | Resposta imediata | Velocidade |
| Criar atmosfera | Movimento sutil e contínuo | Sutileza |
| Explicar uma relação | Posição, conexão | Legibilidade |
| Comemorar/recompensar | Ultrapassagem do alvo, partículas | Encantamento |

### 2. Qual é o público?
- Sob estresse → movimento calmo. Navegando → movimento mais elaborado
- Foco na tarefa → rápido e mínimo. Exploração → pode ser dramático
- Visto 100x/dia → rápido e sutil. Visto uma vez → pode ser dramático

### 3. Qual é o contexto?
- Layout carregado → movimento mais simples. Vazio → pode ser dramático
- Outras animações ativas → coordene ou escalone
- Contêiner pequeno → movimento pequeno

## Hierarquia de decisão em 4 níveis

### Nível 1 — Categoria de movimento

| Categoria | Quando usar |
|----------|------|
| Revelação | Aparecimento de conteúdo |
| Ocultação | Desaparecimento de conteúdo |
| Transição | Entre estados ou visualizações |
| Ênfase | Para chamar a atenção |
| Resposta | Reação a uma interação |
| Ambiente | Atmosfera de fundo |

### Nível 2 — Personalidade do movimento
Adapte à marca. Consulte [motion-personality.md](motion-personality.md).

### Nível 3 — Direção do movimento

| Direção | O que comunica |
|-----------|-------------|
| Para cima | Crescimento, aspiração |
| Para baixo | Acomodação, conclusão |
| Para a esquerda | Retrocesso, partida |
| Para a direita | Avanço, chegada |
| Para fora (aumento de escala) | Importância, surgimento |
| Para dentro (redução de escala) | Dispensa, remoção |
| Em direção ao centro | Foco, convergência |
| Para longe do centro | Distribuição, liberação |

### Nível 4 — Propriedades de implementação
Escolha as propriedades a animar. Consulte [property-selection.md](../reference/property-selection.md).

## Atalho para decidir

```
1. OBJETIVO → O que este movimento FAZ?
   ├── Feedback → curto, ease-out, mínimo
   ├── Entrada → ease-out, de acordo com a personalidade
   ├── Saída → ease-in, 70% da entrada
   ├── Ênfase → pulsação de escala ou cor
   └── Ambiente → lento, contínuo, senoidal

2. PERSONALIDADE → Associe as palavras-chave
   ├── Divertido/saltitante → Lúdica
   ├── Elegante/luxuoso → Premium
   ├── Limpo/profissional → Corporativa
   └── Ousado/dinâmico → Enérgica

3. PROPRIEDADES → Mínimo necessário (duas é o ideal)

4. TEMPO → Consulte a tabela de duração e ajuste por distância/peso

5. CURVA → Entrada=ease-out, Saída=ease-in, Na tela=ease-in-out, Ciclo=senoidal
```

## Avaliação antes da entrega

| Verificação | Pergunta |
|-------|----------|
| Objetivo | A função está clara? |
| Personalidade | Combina com a marca e o contexto? |
| Repetição | Continua agradável na 100ª visualização? |
| Atenção | Respeita o foco do espectador? |
| Hierarquia | Reforça a importância? |
| Camadas | Primária + secundária + ambiente? |
| Tempo | A duração é adequada? |
