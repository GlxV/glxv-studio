# Coreografia

## Regras de entrada coordenada

### 1. Comece pelo protagonista
- Dê ao protagonista o maior deslocamento e a curva de aceleração que mais chama a atenção
- Mantenha os elementos de apoio mais sutis em todas as dimensões

### 2. Coerência da origem espacial
Todos os elementos entram pela mesma direção ou partem de uma origem comum. Misturar direções gera caos.

### 3. Contramovimento

| Movimento do protagonista | Contramovimento | Velocidade relativa |
|-------------|---------------|-------------|
| Entra pela esquerda | O fundo se desloca para a direita | 20-30% |
| Aumenta de escala | A sombra diminui | 10-20% |
| Gira no sentido horário | Os elementos do ambiente se movem no sentido anti-horário | 15-25% |
| Sobe (Y para cima) | A sombra se espalha e suaviza | 20-30% |

## Estrutura da sequência

| Fase | Fração da duração | O que acontece |
|-------|--------------|-------------|
| Preparação | 20-30% | Os elementos entram e a cena se estabelece |
| Ação | 30-40% | Movimento principal e destaque do protagonista |
| Resolução | 30-40% | Acomodação, reações secundárias e respiro |

Após a resolução, mantenha a cena imóvel por 100-200ms antes do próximo movimento.

## Regras de 1/3

**Distância** — Nenhum movimento deve percorrer mais de 1/3 da tela sem um quadro-chave intermediário. Divida o percurso com mudanças de direção, variações de velocidade ou ajustes no arco.

**Elementos** — Com 3+ elementos animados, mantenha no máximo 1/3 em movimento ativo ao mesmo tempo. Escalone os inícios para que o elemento 1 se acomode quando o elemento 3 começar.

## Padrões de escalonamento

| Padrão | Descrição | Melhor aplicação |
|---------|------------|----------|
| Sequencial | Ordem de leitura | Listas, grades |
| Do centro para fora | Irradiação a partir do centro | Conteúdo em destaque, ondulações |
| Aleatório | Tempos variados | Efeitos orgânicos, semelhantes a partículas |
| Onda | Baseado em senoide | Barras de dados, movimento contínuo |
| Inverso | De baixo para cima | Saídas, navegação de volta |

- Use a mesma família de curvas em todos os elementos escalonados
- Varie apenas o instante de início e mantenha a curva
- Como opção, deixe o último elemento ultrapassar ligeiramente o alvo para marcar o fim

## Eventos de movimento compartilhados

Quando vários elementos reagem ao mesmo estímulo
- Todos começam com no máximo 50ms de diferença entre si
- Podem chegar em momentos diferentes (chegada escalonada)
- Use a mesma família de curvas e inicie o movimento no ponto de acionamento

## Direcionamento da atenção

| Técnica | Implementação |
|-----------|---------------|
| Movimento que conduz | Anime o alvo antes do contexto |
| Movimento que acompanha | Termine no ponto focal |
| Movimento ambiente | Mantenha um movimento sutil e contínuo na periferia |
| Movimento que aponta | Oriente o movimento para a chamada à ação (CTA) |

### Profundidade pela velocidade

| Camada | Deslocamento | Velocidade |
|-------|-------------|-------|
| Primeiro plano | 1.0x | Mais rápida |
| Plano intermediário | 0.5x | Média |
| Plano de fundo | 0.2x | Mais lenta |

## Receitas comuns

### Carregamento de painel
1. As estruturas provisórias aparecem gradualmente (100ms)
2. Surge a métrica principal (250ms, ease-out, atraso de 100ms)
3. Os cartões de apoio entram em sequência (50ms de intervalo, 200ms cada)
4. Os dados do gráfico são traçados (300ms, começando junto com os cartões)
5. Uma pulsação ambiente destaca a métrica principal

### Abertura de modal
1. O fundo escurece (200ms)
2. O modal passa de 95%→100% de escala e aparece gradualmente (300ms, atraso de 50ms)
3. O conteúdo aparece gradualmente (200ms, 100ms após o modal)
4. O botão de fechar aparece por último (150ms)

### Atualização de lista (item adicionado)
1. Os itens existentes descem (200ms, ease-in-out)
2. O novo item desliza de cima e aparece gradualmente (250ms, ease-out, atraso de 50ms)
3. A escala ultrapassa levemente o alvo na chegada (3-5%)
