# Como executar os exemplos

Use uma cópia nova e um terminal na raiz do repositório. Revise o código e os manifestos relevantes antes de executar. As dependências são opcionais e ficam separadas dos plugins.

## Expiração do cache

Execute `python -B -m unittest discover -s examples/cache -v`. O [leitor](../examples/cache/cache_case.py) usa uma única consulta e uma sentinela privada para distinguir um None armazenado de uma chave expirada. Os testes forçam a remoção antes e depois da consulta. O arquivo .before contém o defeito intencional.

## Laboratório JVM

O [executor](../examples/jvm/run.py) requer JDK completo, uma distribuição Gradle e os oito JARs de [dependencies.sha256](../examples/jvm/dependencies.sha256) no cache Gradle ou em uma pasta sem subpastas. Ele confere os hashes antes do uso. Forneça as dependências à parte. Os testes rápidos originais usaram Gradle 9.7.1 e JDKs 21 e 17. Em PowerShell, aponte as três variáveis para as pastas correspondentes e execute o comando abaixo.

```powershell
python examples/jvm/run.py --jdk "$env:JAVA_HOME" --gradle "$env:GRADLE_HOME" --deps "$env:GLXV_JARS" --smoke-only
```

Remova `--smoke-only` para medir a carga sintética e coletar perfis. Os resultados descrevem essa carga e essa máquina. Não demonstram desempenho no jogo.

## Aurora

O exemplo Aurora usa Remotion 4.0.551 e HyperFrames Producer 0.10.79. As versões dos pacotes npm são independentes das versões dos plugins opcionais do Codex.

[Remotion](../examples/motion/remotion/) usa uma composição React. [HyperFrames](../examples/motion/hyperframes/) usa um evento de busca no navegador. Cada adaptador renderiza a mesma [cena procedural](../examples/motion/common/scene.mjs) em sua própria linha do tempo. O FFmpeg codifica os quadros com uma [trilha original sintetizada](../examples/motion/common/sound.mjs).

Os arquivos de dependências foram testados com Node 26.4, npm 12, Windows x64, Chrome Headless Shell 158 com WebGL 2 e FFmpeg 8.1. O exemplo Remotion fixa o esbuild para Windows x64. Revise as dependências antes de usar outro sistema. Aponte `GLXV_CHROME` para o executável do Chrome Headless Shell. Preserve a pasta common junto dos projetos e o arquivo examples/locale.txt. Execute cada bloco separadamente a partir da raiz.

```sh
cd examples/motion/remotion
npm ci --ignore-scripts --omit=optional --no-audit --no-fund
node render.mjs
```

```sh
cd examples/motion/hyperframes
npm ci --ignore-scripts --no-audit --no-fund
node render.mjs
```

Use uma pasta limpa porque npm ci substitui a árvore de dependências. Reserve ao menos 1 GB por tomada para quadros temporários. Cada adaptador cria uma pasta em build. Os plugins opcionais [Remotion](https://github.com/openai/plugins/tree/main/plugins/remotion) e [HyperFrames](https://github.com/openai/plugins/tree/main/plugins/hyperframes) oferecem orientação adicional.

## Ferramentas criativas locais

- [Cena e exportação no Blender](../plugins/glxv-creative-studio/skills/blender-procedural/SKILL.md) usa o Python do Blender. O exemplo procura blender no PATH. Também é possível indicar outro executável verificado.
- [Two Currents](../plugins/glxv-creative-studio/skills/procedural-art/SKILL.md) usa Python com PySide6 e NumPy. O FFmpeg monta a sequência.
- [Transcrição](../plugins/glxv-creative-studio/skills/local-transcription/SKILL.md) requer Faster Whisper e arquivos locais CTranslate2. Os [hashes fixados](../plugins/glxv-creative-studio/skills/local-transcription/references/requirements-win-py313.txt) identificam os pacotes testados no Windows com CPython 3.13. Ative o ambiente e use o cache ou indique um snapshot confiável com `--model-dir`. O auxiliar opera offline e não baixa pesos.
- [Revisão de mídia](../plugins/glxv-creative-studio/skills/audiovisual-qa/scripts/scan.py) aceita um arquivo local. Execute `python plugins/glxv-creative-studio/skills/audiovisual-qa/scripts/scan.py clip.mp4`. Confira os eventos no corte, especialmente transições e pausas intencionais.
