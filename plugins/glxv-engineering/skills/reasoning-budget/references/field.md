# Leitura seletiva e contabilidade


PowerShell, para um log local já autorizado:

```powershell
Get-Item .\client.log | Select-Object Length,LastWriteTimeUtc
Select-String -Path .\client.log -Pattern 'Caused by:|Exception|FATAL' -Context 2,4 | Select-Object -First 6
Get-Content .\client.log -Tail 60
```

Correlacione PID, relógios e id da tentativa antes de juntar trechos. Redija segredos antes de compartilhar. Saída repetida ou que perde a primeira falha é sinal de que vale resumir por assinatura. Evite reabrir toda a árvore ou transmitir o histórico completo a revisores.

Uma medição útil declara modelo solicitado e efetivo quando confirmado, esforço, tarefas, tempo, chamadas, entrada, saída e cache conforme relatados. Não some tokens em cache a uma entrada que já os inclui. Preço de API exige tabela vigente e modalidade. Quota da assinatura só pode ser informada pelo próprio produto. Conte caracteres em disco como caracteres.
