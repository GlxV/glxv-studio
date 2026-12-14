# Selective reading and usage accounting

For a local log you have permission to inspect, start with a bounded PowerShell query.

```powershell
Get-Item .\client.log | Select-Object Length,LastWriteTimeUtc
Select-String -Path .\client.log -Pattern 'Caused by:|Exception|FATAL' -Context 2,4 | Select-Object -First 6
Get-Content .\client.log -Tail 60
```

Correlate PID, clock source and attempt ID. Redact secrets before sharing. Group repeating signatures without discarding the first failure. Avoid rereading the whole tree or sending complete histories to reviewers.

## Reading usage correctly

Record task, requested and confirmed model if known, effort, wall time, calls, input, cached input and output as exposed by the runtime. If 12,000 input tokens include 8,000 cached tokens, 4,000 were uncached. Do not add cached input again or double count reasoning already included in output. Missing usage means unknown. File size is not token usage.

A cache hit is an observation about one request. For an API comparison keep a stable prefix, model, tools, evidence and output criteria. Alternate run order and separate cold and warm samples. Price requires the applicable API rates. Only the product can report subscription quota. Before delegating a 40 MB log, send a small redacted failure window and its locator, then expand only if the causal event lies outside it.

[OpenAI · Reasoning](https://developers.openai.com/api/docs/guides/reasoning) · [OpenAI · Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
