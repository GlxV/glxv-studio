# Operação offline no Windows

## Localizar o modelo

O script resolve `models--Systran--faster-whisper-base\refs\main` e abre `snapshots\<revisão>` na mesma pasta. Procura a raiz do Hub em `HF_HUB_CACHE`, `HUGGINGFACE_HUB_CACHE`, depois `HF_HOME\hub` ou no cache padrão do usuário. Um link de tamanho aparente zero pode apontar para um arquivo válido. Use `Get-FileHash` no próprio link para testar a leitura.

Para selecionar uma cópia local multilíngue confiável sem alterar o cache, passe a pasta que contém `model.bin`, `config.json`, `tokenizer.json` e `vocabulary.txt` ou `vocabulary.json`. Um arquivo Whisper `.pt` avulso não serve. A variante `small.en` só admite `--language en`.

```powershell
$repo = "$HOME\.cache\huggingface\hub\models--Systran--faster-whisper-base"
$rev = (Get-Content -Raw -LiteralPath "$repo\refs\main").Trim()
$modelo = "$repo\snapshots\$rev"
Get-FileHash -LiteralPath "$modelo\model.bin" -Algorithm SHA256
& $py -I -B -X utf8 "$skill\scripts\transcribe.py" $entrada --output-dir $saida --model-dir $modelo
```

## Resolver falhas

| Sintoma | Ação |
|---|---|
| Usuário pediu trabalho offline e faltam componentes | Verifique o ambiente e as cópias locais dos modelos. Se faltarem, indique o arquivo ou pacote ausente. Evite buscar pesos, tokens ou serviços remotos. |
| `metadata_errors` ao passar uma mídia diretamente ao Faster Whisper | Use o script da skill. Ele abre o arquivo com PyAV, decodifica a faixa para mono a 16 kHz e entrega amostras ao modelo. |
| Áudio ausente, silêncio ou nenhuma fala | Confira a faixa com `ffprobe -v error -select_streams a -show_entries stream=index,codec_name:stream_tags=language -of json $entrada`. Use a posição na lista de áudio, começando em zero. O filtro de voz pode omitir fala fraca. |
| Mídia recusada | Prefira arquivos autocontidos como WAV, MP3, FLAC, MP4, M4A, MKV, WebM ou Ogg. Listas externas, URLs e caminhos UNC são recusados. Em mídia longa, a memória cresce com a duração. Divida em cópias temporárias e preserve os deslocamentos quando necessário. |
| Descontinuidade acima de 250 ms | Confirme os PTS e normalize uma cópia com a linha do tempo correta. O script considera o atraso inicial positivo da faixa quando há PTS. |
| Destino ocupado ou hash divergente | Preserve os originais. Gere nova versão em outra pasta e compare antes de substituir. |

## Verificar

`verify.py` relê SRT e VTT em UTF-8, compara tempos, texto, ordem, limites e hashes com o JSON e o TXT. Um código de saída diferente de zero indica falha. A comparação detecta alterações após a exportação, inclusive ajustes editoriais legítimos.

Para áudio de teste com uma frase por bloco, acrescente `--reference roteiro.json`. Use uma lista de objetos como `[{"start":0.5,"end":3.6,"text":"O sol nasceu atrás das montanhas."}]`, em segundos. A verificação exige texto e divisão idênticos e informa a diferença em milissegundos de cada borda. Avalie essa diferença de acordo com a referência disponível.

A segmentação procura manter até duas linhas de 42 caracteres e seis segundos usando tempos por palavra. Confira trechos com fala rápida, palavras extensas ou alinhamento incompleto. O JSON segue os tempos do modelo. Revise a sincronização antes de publicar.

## Dependências

Para reconstruir em um **novo** ambiente Python 3.13 x64 no Windows, use as 24 wheels verificadas em uma pasta local e o [arquivo de versões e hashes](requirements-win-py313.txt). Defina `$novo` como caminho ainda livre e `$wheels` como a pasta das wheels.

```powershell
if (Test-Path -LiteralPath $novo) { throw 'Escolha uma pasta nova.' }
py -3.13 -I -B -m venv $novo
$pythonNovo = "$novo\Scripts\python.exe"
& $pythonNovo -I -B -m pip --isolated --disable-pip-version-check --no-cache-dir install --no-index --only-binary=:all: --require-hashes --find-links $wheels -r "$skill\references\requirements-win-py313.txt"
if ($LASTEXITCODE -eq 0) {
    & $pythonNovo -I -B -m pip --isolated --disable-pip-version-check --no-cache-dir check
}
```

Esse inventário cobre a versão do Python e a plataforma testadas. Os pesos e as wheels permanecem fora do plugin. Para atualizar, valide o novo ambiente e uma transcrição de controle antes da troca. Para reverter, aponte `$py` e `--model-dir` para as versões anteriores.
