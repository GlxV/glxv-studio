# Leitura seletiva e contabilidade


PowerShell, para um log local já autorizado:

```powershell
Get-Item .\client.log | Select-Object Length,LastWriteTimeUtc
Select-String -Path .\client.log -Pattern 'Caused by:|Exception|FATAL' -Context 2,4 | Select-Object -First 6
Get-Content .\client.log -Tail 60
```

Correlacione PID, relógios e id da tentativa antes de juntar trechos. Oculte segredos antes de compartilhar. Saída repetida ou que perde a primeira falha é sinal de que vale resumir por assinatura. Evite reabrir toda a árvore ou transmitir o histórico completo a revisores.

Uma medição útil declara modelo solicitado e efetivo quando confirmado, esforço, tarefas, tempo, chamadas, entrada, saída e cache conforme relatados. Não some tokens em cache a uma entrada que já os inclui. Preço de API exige tabela vigente e modalidade. Quota da assinatura só pode ser informada pelo próprio produto. Conte caracteres em disco como caracteres.

## Como interpretar o consumo

Se 12.000 tokens de entrada incluem 8.000 em cache, 4.000 ficaram fora dele. Evite também somar tokens de raciocínio já incluídos na saída. Consumo ausente é desconhecido. Uma ocorrência de cache vale para aquele pedido. Em comparações de API, mantenha prefixo, modelo, ferramentas, evidências e critérios de saída estáveis. Alterne a ordem e separe execuções frias das aquecidas. Antes de delegar a leitura de 40 MB, envie um trecho pequeno sem dados privados e a localização da falha. Amplie a janela só se a causa estiver fora dela.

[OpenAI · Reasoning](https://developers.openai.com/api/docs/guides/reasoning) · [OpenAI · Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
