[English](https://github.com/GlxV/glxv-studio/tree/en) · [Português (Brasil)](https://github.com/GlxV/glxv-studio/tree/pt-br)

<img src="docs/images/banner.png" alt="GLXV Studio — Engineering / Creative Studio" width="100%">

# GLXV Studio

**Um ecossistema adaptável de plugins de engenharia e criação para o OpenAI Codex.**

[Instalar](#instalação) · [Demonstrações](#aurora) · [33 skills](docs/skills.md) · [Exemplos](docs/examples.md) · [Novidades](CHANGELOG.md) · [Contribuir](CONTRIBUTING.md)

### <img src="plugins/glxv-engineering/assets/logo.png" width="36" alt=""> [GLXV Engineering](plugins/glxv-engineering/) · 26 skills

Isolar uma condição de corrida, inspecionar bytecode Java, validar uma ponte no Minecraft ou medir tempos de quadro.

### <img src="plugins/glxv-creative-studio/assets/logo.png" width="36" alt=""> [GLXV Creative Studio](plugins/glxv-creative-studio/) · 7 skills

Dirigir uma sequência, criar cenas no Blender, desenhar com código, gerar legendas locais ou detectar congelamentos.

<details>
<summary>Princípios de uso</summary>

- **Adaptável · Adaptive** — Comece pela menor verificação capaz de mudar uma decisão.
- **Verificável · Verifiable** — Distinga o sucesso da compilação de um efeito observado no jogo.
- **Extensível · Extensible** — Escolha um ou dois plugins e consulte referências sob demanda.

</details>

<a id="aurora"></a>

## Aurora · Uma cena, dois renderizadores

[![Seis quadros da vinheta Aurora](docs/images/sequence.jpg)](examples/motion/)

[Imagem da animação](docs/images/aurora.jpg) · [Assistir Remotion ↗](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Aurora-Remotion.mp4) · [Assistir HyperFrames ↗](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Aurora-HyperFrames.mp4) · [Explorar os dois adaptadores](examples/motion/)

Dois adaptadores renderizaram sete segundos em 1920 × 1080 a 30 fps. Os 210 quadros decodificados coincidiram nesta composição. A cena e a trilha são compartilhadas. O resultado não demonstra equivalência geral entre os motores.

| Tsukimi · Blender | Two Currents · Desenho com código |
|:---:|:---:|
| [![Jardim lunar procedural com ponte e cerejeira](docs/images/tsukimi.jpg)](plugins/glxv-creative-studio/skills/blender-procedural/scripts/moongarden.py) | [![Oito etapas do desenho de duas carpas](docs/images/koi.png)](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Two-Currents.mp4) |
| O GLB da miniatura foi reimportado com 14 objetos de malha e 27 materiais. [Código da cena](plugins/glxv-creative-studio/skills/blender-procedural/scripts/moongarden.py) | O vídeo mostra as operações reais de desenho em 725 quadros. [Assistir ao processo](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Two-Currents.mp4) · [Código do desenho](plugins/glxv-creative-studio/skills/procedural-art/scripts/koi.py) |

## Instalação

Com acesso ao repositório e uma CLI do Codex com `codex plugin --help`, baixe a versão em [português brasileiro](https://github.com/GlxV/glxv-studio/releases/download/v1.1.0/glxv-studio-1.1.0-pt-br.zip) ou [inglês](https://github.com/GlxV/glxv-studio/releases/download/v1.1.0/glxv-studio-1.1.0-en.zip). Extraia um ZIP em uma pasta permanente de caminho curto. Execute os comandos nela, ao lado de `.agents/`. Use apenas as linhas **plugin add** dos plugins desejados.

```sh
codex plugin marketplace add .
codex plugin add glxv-engineering@glxv-studio
codex plugin add glxv-creative-studio@glxv-studio
codex plugin list --marketplace glxv-studio
```

**Abra uma nova sessão.** Se preferir, clone `en` ou `pt-br` e execute os mesmos comandos na raiz do clone. Mantenha a pasta de origem. As versões compartilham IDs. Use uma por perfil. Para trocar, remova antes os plugins GLXV instalados e o marketplace.

<details><summary>Desinstalar</summary>

```sh
codex plugin remove glxv-engineering@glxv-studio
codex plugin remove glxv-creative-studio@glxv-studio
codex plugin marketplace remove glxv-studio
```

</details>

## Experimente

O idioma do usuário orienta as respostas em ambas as edições. O Codex controla a [descoberta de skills](https://developers.openai.com/codex/skills). Mencione a skill para explicitar a escolha. O roteador orienta tarefas com várias especialidades. Ele não intercepta pedidos, impõe fluxos ou altera configurações do modelo.

```text
$glxv-engineering:systematic-debugging
Force a remoção da chave entre as leituras do cache. Teste também valores nulos armazenados.
```

```text
$glxv-creative-studio:audiovisual-qa
Localize congelamentos e silêncios na exportação. Quais quadros você inspecionou?
```

## Já usa Superpowers?

Experimente o GLXV para montar uma matriz de loaders do Minecraft, depurar código nativo no Windows, realizar medições reproduzíveis ou passar o trabalho para uma etapa criativa. Guias curtos remetem a referências detalhadas para preservar o foco do contexto. Onze fluxos de engenharia adaptam o [Superpowers](https://github.com/obra/superpowers). Compare pacotes com funções comuns em perfis separados.

Em uma comparação pequena, ambos resolveram os casos de conversão e cache. No caso do HUD, o Superpowers inicialmente distinguiu melhor suporte a cada loader e interoperabilidade. Revisamos o GLXV e repetimos esse caso. Houve uma amostra por condição, com o mesmo modelo configurado e sem ferramentas. O exercício não comprova superioridade, qualidade de roteamento ou economia de tokens.

[Comparação atualizada](docs/verification.md) · A segunda rodada avaliou o HUD e a replicação de dados. A revisão recuperou controles de desempenho e manteve a distinção entre suporte individual e operação conjunta.

## Requisitos

A descoberta no Codex foi verificada em Windows x64 com a CLI 0.172.0 e o runtime Desktop 0.177.4. A CI em Linux cobre apenas estrutura e testes offline. O Codex em Linux e macOS continua sem validação. No Windows, prefira caminhos curtos para o clone, a extração e a compilação. Algumas ferramentas ainda aplicam [limites de caminho](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation).

As ferramentas opcionais são instaladas à parte. Os exemplos usaram Python 3.13, JDK 17/21 e Gradle 9.7.1, Blender 4.5.9 LTS, PySide6, NumPy, FFmpeg/FFprobe 8.1 e Faster Whisper 1.2.1 com pesos Base locais e fala sintética limpa em português. O exemplo Remotion fixa o esbuild para Windows x64. Consulte a [preparação dos exemplos](docs/examples.md). A revisão visual usou quadros amostrados. O MC Pilot requer `mct` compatível e um cliente autorizado. O cliente original estava offline. Não há resultado de jogabilidade ou FPS.

[Contribuir](CONTRIBUTING.md) · [MIT](LICENSE) · [Avisos de terceiros](THIRD_PARTY_NOTICES.md)

Projeto independente da comunidade. Agradecemos a Jesse Vincent, Superpowers, colaboradores do MC Pilot e LottieFiles.
