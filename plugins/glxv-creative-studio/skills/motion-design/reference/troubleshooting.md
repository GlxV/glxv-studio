# Solução de problemas

## Movimento robótico
- Interpolação linear → use ease-out (entrada) ou ease-in-out
- Trajetórias retas → acrescente um arco de 10-20px no ponto médio
- Ritmo uniforme → escalone os elementos em intervalos de 50-100ms
- Tudo sincronizado → defase os inícios e as paradas em 50-150ms
- Sem movimento secundário → acrescente sombra, reação do ícone e movimento ambiente

## Sensação de lentidão excessiva
- Duração acima do limite do tipo → consulte a tabela de duração
- Uso de ease-in-out onde caberia ease-out → ease-out dá sensação de maior rapidez
- Antecipação excessiva → reduza para 10% ou remova
- Escalonamento além do limite → total <500ms
- Acomodação muito longa após ultrapassar o alvo → aumente o amortecimento

## Movimento rápido demais ou brusco
- Duração abaixo do mínimo → modais 300ms+, páginas 400ms+
- Sem suavização → adicione pelo menos ease-out
- Sem resolução → acrescente 50-100ms de acomodação
- Sem antecipação em movimentos amplos → acrescente 100-200ms de preparação

## Aparência amadora ou sem profundidade
- Apenas movimento primário → acrescente o secundário e o ambiente
- Apenas opacidade → combine com posição ou escala
- Mesma curva em tudo → diferencie as curvas primária e secundária
- Sem continuidade da ação → atrase os elementos filhos em 50-150ms
- Sem ultrapassagem do alvo → acrescente 3-10%

## Distração excessiva
- Muitos elementos em movimento → aplique a regra de 1/3
- Amplitude excessiva → reduza ao mínimo
- Protagonistas competindo → use um por vez e escureça os demais
- Ambiente muito evidente → use 10-20% de amplitude e reduza a velocidade
- Sem respiro → pause 100-200ms entre batidas

## Falta de personalidade
- Curva padrão → aplique a curva característica do arquétipo
- Mesma duração para tudo → use o conjunto de durações da personalidade
- Entrada inconsistente → defina uma para o projeto
- Mistura de arquétipos → escolha um para 90% ou mais dos casos

## Sensação de inconsistência
- Curvas diferentes para o mesmo tipo → padronize por tipo de movimento
- Duração variável para o mesmo tipo → use o conjunto de durações com consistência
- Direção de entrada variável → use uma origem comum em tudo
- Ultrapassagem do alvo inconsistente → aplique as regras de modo uniforme

## Desempenho (perda de quadros)
- Animação de width/height/margin → use transform
- Elementos demais → mantenha menos de 20 por área visível
- Sombras/filtros complexos → simplifique ou pré-renderize
- Sem aceleração por GPU → use transform + opacity
- Tudo simultâneo → escalone para distribuir a carga

## Diagnóstico rápido

1. Sem interpolação linear no deslocamento espacial
2. Duração adequada ao tipo de elemento
3. Camadas primária e secundária
4. Personalidade consistente
5. Curva correta para a direção
6. Regra de 1/3 da tela
7. Regra de 1/3 dos elementos
8. Continuidade da ação presente
9. Todo movimento tem propósito
10. Continua agradável na 100ª visualização

## Erros de personalidade
- **Lúdica** — Ultrapassar o alvo em mais de 25% sugere defeito. Nem tudo precisa saltar. Um salto muito curto parece uma falha
- **Premium** — Sutileza excessiva torna o movimento invisível. Lentidão excessiva gera espera. Movimento zero sugere defeito
- **Corporativa** — Conservadorismo excessivo entedia. Curvas lúdicas abalam a confiança. Movimentos idênticos geram monotonia
- **Enérgica** — Com tudo no máximo, nada se destaca. Evite o excesso de partículas. Sem acomodação, surge o caos
