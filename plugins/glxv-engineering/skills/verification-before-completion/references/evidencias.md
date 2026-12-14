# Prova mínima e lacunas frequentes

| Alegação | Evidência relevante | Lacuna comum |
| --- | --- | --- |
| Compilação concluída | Comando concluído e artefato esperado da revisão atual | arquivo de uma execução anterior |
| Teste protege a regressão | mesma entrada falha pelo motivo certo e passa na correção | teste filtrado, desativado ou sem asserção útil |
| Integração funciona | caminho entre os componentes reais e resultado persistido | um mock absorveu o efeito relevante |
| Aplicativo utilizável | versão executada, fluxo real e estado final observado | processo vivo sem fluxo validado |
| Compatível | matriz de versões e cenários efetivamente exercitados | uma única combinação extrapolada |
| Mais rápido | mesma carga e condições, repetições, dispersão e métrica | impressão visual ou média isolada |
| Pronto para integrar | diff completo, critérios atendidos e verificações da combinação pretendida | base avançou após os testes |

## Captura no PowerShell

Com um projeto de teste Python já revisado e `$log` apontando para um arquivo novo autorizado, separe a execução do filtro de saída.

```powershell
python -m unittest discover -s tests *> $log
$codigo = $LASTEXITCODE
Get-Content -LiteralPath $log -Tail 30
Select-String -LiteralPath $log -Pattern 'FAILED|ERROR|skipped|Ran [0-9]+ tests'
```

Confirme que o comando realmente iniciou. Guarde o código logo após o processo nativo. Consulte o relatório completo ao encontrar falhas, contagens incompatíveis ou saída truncada. O código zero pode acompanhar zero testes encontrados. Um processo ainda rodando não tem veredito final. Remova dados sensíveis dos trechos compartilhados.

## Fechar uma entrega parcial

Relacione requisito, revisão, comando ou observação e limite. Exemplo hipotético “Na cópia local, 18 testes executados, 17 passaram e 1 foi ignorado por falta de GPU. O pacote novo abriu. A reprodução do encerramento inesperado em tela cheia continua pendente.” Se o pacote for substituído, repita a verificação que dependia dele.
