# Separar tempo, ordem e resíduo

Fixe versão, semente, agendamento e grau de paralelismo quando possível. Compare a frequência por tentativas equivalentes, incluindo as falhas. Teste o caso isolado, depois em ordem invertida e novamente com concorrência. Se só falha em conjunto, reduza o prefixo preservando a ordem e execute o suspeito seguido da vítima numa nova cópia. Um efeito dependente de dois testes pode escapar à investigação individual.

## Esperar uma condição

Prefira assinar eventos antes da ação. Se só houver leitura, use relógio monotônico, prazo limitado e estado atualizado. Filtre pelo identificador da operação para descartar eventos antigos. Exemplo em JavaScript para um leitor síncrono rápido que devolve o histórico atual.

```js
async function aguardar(ler, corresponde, minimo = 1, prazoMs = 2000) {
  const fim = performance.now() + prazoMs
  let encontrados = []
  for (;;) {
    encontrados = ler().filter(corresponde)
    if (encontrados.length >= minimo) return encontrados
    const restante = fim - performance.now()
    if (restante <= 0) throw new Error('Eventos observados ' + encontrados.length + '/' + minimo)
    await new Promise(resolve => setTimeout(resolve, Math.min(20, restante)))
  }
}
```

Por exemplo, filtre `e => e.id === id && e.tipo === 'quadro'` e espere dois eventos. Se o histórico for descartável, acumule os eventos na assinatura e solte o ouvinte em `finally`. Se a duração for o comportamento testado, sincronize o início antes de avançar um relógio virtual ou medir o intervalo real com margem justificada.

## Qual teste criou o arquivo?

O [auxiliar Python](../scripts/find_polluter.py) observa uma criação persistente entre processos. Use Python 3.10+ em raiz descartável, sem escritores concorrentes. Exemplo PowerShell, com `$skill` apontando para esta skill.

```powershell
python -I "$skill/scripts/find_polluter.py" 'temp/estado.json' 'tests/**/test_*.py'
python -I "$skill/scripts/find_polluter.py" 'temp/estado.json' 'tests/**/test_*.py' --run -- python -B -m unittest '{test}'
$LASTEXITCODE
```

A primeira chamada só lista. Antes da segunda, revise o executor e os testes. Use um executável confiável, de preferência por caminho absoluto. O argumento `{test}` ocupa uma posição inteira e recebe um caminho relativo à raiz. Ajuste o executor para aceitar um arquivo por chamada. O script não cria um ambiente isolado, não apaga o resíduo e não controla descendentes deixados pelo executor.

O código 1 indica que o alvo surgiu, inclusive se o teste falhou. Confira também `returncode`. Zero com `clean` cobre apenas os processos selecionados. Zero com `preview` indica simulação. Código 2 indica falha de execução, tempo excedido, seleção vazia ou estado inicial inadequado. Um arquivo transitório, alteração em memória ou contaminação entre testes no mesmo processo exige instrumentar o executor. Confirme o suspeito em uma cópia nova, com e sem o teste.
