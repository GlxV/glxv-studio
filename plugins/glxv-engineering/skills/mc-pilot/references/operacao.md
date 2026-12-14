## Escopo dos testes locais

Use apenas uma rede de teste isolada e descartável. Restrinja os serviços em modo offline à interface de loopback. Nunca os exponha em uma interface pública acessível. Os exemplos com --eula exigem que o operador já tenha aceitado os termos aplicáveis. Não altere a autenticação de servidores existentes. Antes de executar qualquer arquivo baixado, confira seu hash com o fornecido pelo distribuidor.

## Como identificar versões compatíveis

As versões de cliente disponíveis dependem do suporte do mod de cliente do mct. Consulte a lista para evitar suposições:

```bash
mct client search --loader fabric --version <mc-version>
```

- Execute o servidor na mesma versão do Minecraft que o cliente, salvo indicação contrária nas notas de `client search` (por exemplo, quando uma versão de servidor com apenas correções exige um cliente de versão próxima).
- Mantenha valores separados para as versões do cliente e do servidor em perfis, scripts, relatórios e nomes de instâncias.

## Como testar em ambientes locais descartáveis

Quando o usuário perguntar se um recurso do Minecraft funciona, teste-o de fato com um servidor e um cliente reais, a menos que ele peça explicitamente apenas um plano ou uma análise estática.

- Prefira aguardar estados, eventos ou condições a esperar por intervalos fixos às cegas.
- Use `mct events wait`, `mct wait-log`, `mct gui wait-open`, `mct gui wait-update`, `mct client wait-ready` ou comandos de consulta com condições de espera, quando disponíveis.
- Faça capturas de tela para verificar comportamento visual, alinhamento da interface, HUD e pacotes de recursos ou investigar falhas difíceis de interpretar.
- Diante de uma falha inesperada, examine, conforme o caso, `eventsSinceLastCall`, `lastEventType`, `mct events tail`, os logs do servidor e uma captura de tela antes de tentar novamente.
- Encerre apenas os processos de cliente e servidor que você iniciou, salvo se o usuário pedir explicitamente que mantenha o ambiente em execução.

## Preparação do ambiente

1. Confirme que `mct` está disponível:

```bash
mct --cli-version
```

2. Consulte a interface de linha de comando (CLI) e o contexto do projeto:

```bash
mct schema
mct info
```

3. Se for um projeto de teste novo, inicialize-o em uma cópia isolada do projeto. Mantenha tudo que o teste usa nesse diretório, com os servidores em `run/<name>/` e as capturas de tela em `.mct/`. O comando `init` configura o Git para ignorar ambos. Excluir o diretório remove todo o ambiente.

```bash
mct init --name <plugin-or-test-name>
```

4. Coloque um servidor em `run/<name>/`. O mct não baixa servidores. Baixe o JAR por conta própria, como neste exemplo com o Paper:

```bash
mkdir -p run/paper-<mc>
curl -fsSL -o run/paper-<mc>/paper.jar "$(curl -fsSL https://fill.papermc.io/v3/projects/paper/versions/<mc>/builds/latest | jq -r '.downloads."server:default".url')"
cp build/libs/<plugin>.jar run/paper-<mc>/plugins/   # mkdir plugins/ first
```

O Velocity usa a mesma API com `projects/velocity`. O Spigot exige o BuildTools. Os JARs do Minecraft vanilla vêm do manifesto de versões da Mojang.

Na primeira inicialização, o mct grava `online-mode=false` e uma porta livre em `server-port` ao criar o arquivo `server.properties`, caso ele ainda não exista. Um diretório novo do Paper dispensa outras configurações. Após cada recompilação, copie o JAR recompilado do plugin para `plugins/` e reinicie o servidor. Enquanto está ativo, o PluginClassLoader mantém o JAR antigo e o carregamento tardio de classes falha com `NoClassDefFoundError`.

5. Crie um cliente. Inclua o nome do plugin ou teste no nome da instância. Nunca use nomes genéricos como `fabric-1.20.4`.

```bash
mct client create fabric-<test>-<mc> --version <mc> --mute
```

Os clientes aceitam `--loader fabric|forge|neoforge` (fabric por padrão). Ao testar comportamentos de mods específicos de um loader, inclua o loader no nome da instância, como neste exemplo:

```bash
mct client create forge-<test>-<mc> --loader forge --version <mc> --mute
```

O Forge 1.12.2 permite escolher a compilação. Consulte as opções primeiro, use Java 8 e fixe a compilação escolhida:

```bash
mct client search --loader forge --version 1.12.2
mct client create forge-<test>-1.12.2 --loader forge --version 1.12.2 \
  --forge-version 14.23.5.2864 --java /path/to/java-8 --mute
```

Em computadores com Apple Silicon, use o Java 8 x86_64 sob o Rosetta para a versão 1.12.2, pois as bibliotecas nativas do LWJGL2 dessa versão são x86_64.

6. Adicione um perfil a `mct.json`. No perfil, `servers` lista diretórios de `run/`. Na raiz, `servers` contém configurações opcionais de inicialização por servidor. Use `java` sempre que o servidor precisar de um Java diferente do disponível no PATH:

```json
{
  "project": "<name>",
  "defaultProfile": "dev",
  "profiles": {
    "dev": { "servers": ["paper-<mc>"], "clients": ["fabric-<test>-<mc>"] }
  },
  "servers": {
    "paper-<mc>": { "java": "/path/to/java-21/bin/java", "jvmArgs": ["-Xmx2G"] }
  }
}
```

Se o diretório de um servidor contiver mais de um JAR, defina também `"jar": "<file>"` na configuração desse servidor.

7. Inicie o ambiente e aguarde até que esteja pronto:

```bash
mct up --eula
```

Para depurar a inicialização em etapas separadas:

```bash
mct server start <server> --eula      # waits until reachable; fails with phase + console tail
mct client launch <client>
mct client wait-ready <client>
```

Antes de iniciar, `server start` verifica se o operador aceitou o EULA (`--eula` registra o aceite), se `online-mode` está desativado e se a porta está livre. Se o servidor encerrar inesperadamente durante a inicialização, o comando retorna `SERVER_EXITED` com as últimas linhas do console em `details.recentLines`. Leia essas linhas antes de tentar novamente.

Por padrão, `client wait-ready` aguarda até que o cliente esteja conectado e o jogador esteja no mundo. O comando tenta reconectar automaticamente quando o cliente está parado na tela de título ou de desconexão. Se o tempo limite expirar, há outro problema. Consulte os diagnósticos retornados (`screenCategory`, `disconnectReason`, `reconnectAttempts`), `mct server status` e o log do servidor antes de levantar hipóteses.

O comando `up` se recusa a iniciar clientes quando o ponto de entrada (o proxy, se houver, ou o primeiro backend) está com online-mode ativado. Os clientes do mct usam contas offline e o servidor os rejeita com "Failed to login: Invalid session" (`登录失败：无效会话`). Apenas no ambiente de teste isolado e descartável, defina essa opção como false em `server.properties` / `velocity.toml` / `config.yml` e reinicie. Nunca tente resolver isso repetindo a operação. O problema não se resolve sozinho.

Os comandos `up` e `down` informam o `profile` em que atuaram. Confira se corresponde ao perfil solicitado antes de considerar qualquer resultado como evidência. Se `--profile` indicar um nome desconhecido, o comando rejeita a solicitação e lista os nomes disponíveis, sem substituí-lo silenciosamente pelo padrão.

Quando `mct events wait` / `mct chat wait` exceder o tempo limite, leia `details` do erro antes de mexer no plugin. Os campos `observedOfType` e `recentEvents` mostram o que de fato chegou no intervalo (sem os códigos de cor `§`), e `typeCounts` ajuda a identificar erros de digitação em `--type`. A ausência de correspondência com um padrão não comprova defeito no plugin.

## Redes com proxy (Velocity / BungeeCord)

O proxy ocupa outro diretório em `run/`. Os comandos `start`/`stop`/`exec`/`wait-log` funcionam da mesma forma. Cabe a você configurar o proxy e o encaminhamento, pois o mct não grava essas configurações. Exemplo de perfil:

```json
{ "servers": ["lobby", "game"], "proxy": "velocity", "clients": ["<client>"] }
```

Inicie o proxy uma vez para gerar a configuração e depois edite-a:

- No `velocity.toml` do Velocity, defina `online-mode = false`, crie entradas em `[servers]` que apontem para `127.0.0.1:<server-port>` de cada backend, defina `try = [...]` e mantenha uma seção `[forced-hosts]` explicitamente vazia. Sem ela, o Velocity usa hosts de exemplo que apontam para servidores inexistentes e se recusa a iniciar.
- Para encaminhamento moderno (`player-info-forwarding-mode = "modern"`, backends Paper 1.13+), copie o conteúdo de `forwarding.secret` do proxy para `config/paper-global.yml` de cada backend, em `proxies.velocity.enabled: true` / `secret` (nas versões 1.13–1.18, `paper.yml` → `settings.velocity-support`).
- Para encaminhamento legado (BungeeCord ou Velocity `legacy`), defina `ip_forward: true` no `config.yml` do proxy e `settings.bungeecord: true` no `spigot.yml` de cada backend.
- Ao trocar de modo, desative o outro nos backends. Manter `bungeecord: true` junto com o encaminhamento moderno do Velocity ou fazer o inverso leva o Paper a rejeitar a negociação inicial da conexão.

Antes de iniciar qualquer componente, `mct up` verifica se todas as portas dos backends constam no proxy, se o segredo de encaminhamento coincide e se o encaminhamento está ativado nos backends. Divergências geram `PROXY_CONFIG_MISMATCH` com a lista de problemas. O campo `proxyWarnings` lista as verificações ignoradas porque algum arquivo de configuração ainda não havia sido gerado. Os clientes se conectam à porta do proxy.

Exemplo de teste de troca de servidor:

```bash
mct up                                         # client joins via proxy into the first backend
C=$(mct server status game | jq .data.logCursor)
mct chat command "server game"                 # proxy /server command switches backend
mct client wait-ready <client>                 # confirm re-entered world after switch
mct wait-log --server game --grep "joined the game" --after "$C"
```

## Regras de isolamento

Testes paralelos podem entrar em conflito se reutilizarem nomes de instâncias, portas ou diretórios de projeto.

- Use nomes exclusivos de projeto, servidor e cliente para cada teste.
- Verifique se já existem processos em execução antes de criar ou iniciar instâncias:

```bash
mct server status
mct client list
```

- Se uma instância em execução pertencer a outra tarefa, use novos nomes para a tarefa atual.
- Prefira `--client <name>` sempre que puder haver mais de um cliente.

## Procedimentos básicos de verificação

### Verificações gerais

```bash
mct chat command "gamemode creative @s"
mct position get
mct block get <x> <y> <z>
mct inventory get
mct status all
mct chat history --last 10
```

Por padrão, `mct chat command` usa roteamento automático e dá preferência ao contexto de um jogador real quando há um cliente disponível. Para forçar uma rota, use `--via client` ou `--via server`.

### Resultados assíncronos

Aguarde eventos, registros no log ou condições:

```bash
mct events wait --type chat.received --match "purchased" --timeout 10
mct gui wait-open --timeout 10
mct inventory held --wait 10 --type minecraft:diamond
```

### Console e logs do servidor

O comando `mct server exec` retorna as linhas de log geradas pelo comando executado, dispensando uma leitura posterior do log:

```bash
mct server exec "data get entity @e[tag=probe,limit=1] Health"
# → data.output: ["... has the following entity data: 20.0f"], data.cursor: 18234
```

Para verificar algo que o servidor só registra depois, aguarde a partir de um cursor obtido antes da ação. A opção `--after` também considera linhas já gravadas, o que evita uma condição de corrida:

```bash
C=$(mct server status | jq .data.servers[0].logCursor)   # or .data.cursor from server exec
mct chat command "shop buy diamond"
mct wait-log --grep "purchased diamond" --after "$C" --timeout 10
```

Nos demais casos, leia diretamente o log do servidor em `run/<name>/logs/latest.log` (no BungeeCord, `proxy.log.0`). O comando `mct server status` exibe o `logPath`. A saída anterior à inicialização do sistema de logs fica em `run/<name>/.mct-console.log`.

Limpe o estado antes de iniciar um novo intervalo de verificação:

```bash
mct events clear
mct chat clear
```

### Testes de interfaces e menus

```bash
mct chat command "shop"
mct gui wait-open --timeout 10
mct gui layout
mct gui snapshot
mct gui screenshot --output ./shop.png
mct gui click <slot>
mct gui wait-update --timeout 5
mct inventory get
```

Ao validar coordenadas da interface, use `mct gui layout` antes de comparar imagens. O comando retorna os limites da interface, as coordenadas do título e os centros dos slots.

### Proteção de blocos

```bash
mct chat command "tp @s <x> <y> <z>"
mct block break <x> <y> <z>
mct events wait --type chat.received --match "permission|protect|deny" --timeout 5
mct block get <x> <y> <z>
```

### Pacotes de recursos

Não clique em capturas de tela para aceitar pacotes de recursos. Use a ação do mod:

```bash
mct resourcepack status
mct resourcepack accept
mct resourcepack status
```

### Morte do jogador

Se o teste envolver ações perigosas:

```bash
mct status health
mct client respawn
mct client wait-ready
```

Confira `isDead`, `awaitingRespawn`, `onDeathScreen`, `deathCount` e `recentDeaths`. Quando a morte não for o objetivo específico do teste, use proteção, modo criativo, teletransporte seguro, armadura ou dificuldade pacífica.

### Capturas de tela

Use as capturas de tela como evidência. Evite capturas meramente decorativas:

```bash
mct screenshot --output ./before.png
mct gui screenshot --output ./gui.png
```

Depois, examine o arquivo de imagem. Para analisar a geometria da imagem, use os comandos auxiliares:

```bash
mct image bbox <image.png>
mct image locate-template <screenshot.png> <template.png> --expected <x,y,w,h>
```

### Evidências em vídeo com gravação nativa

Quando o usuário pedir uma gravação ou o teste exigir vídeo para avaliar o tempo ou o movimento, use o gravador do mod:

```bash
mct record doctor
mct record status --client <client>
mct record start <unique-name> --client <client>
# Perform the test using normal commands and condition waits
mct record status --client <client>
mct record stop --client <client>
mct record view <unique-name> --client <client> --probe
```

- A saída padrão é um vídeo sem áudio em resolução nativa de 1920×1080, com taxa solicitada de 30 fps. Não há captura da área de trabalho nem ampliação da imagem. As dimensões nativas do framebuffer devem coincidir com as solicitadas. Em caso de divergência, confira `sourceWidth`/`sourceHeight` e redimensione explicitamente a janela do jogo ou escolha `--width`/`--height` de acordo com as dimensões reais. Em telas HiDPI, as dimensões podem diferir do tamanho lógico da janela.
- A captura opcional do áudio do jogo é um protótipo para Minecraft 1.20.1. Defina o argumento da JVM do jogo `-Dmct.record.audio=true` antes da inicialização e mantenha o som do jogo ligado (`client create/launch --no-mute` para clientes gerenciados). A gravação captura a mixagem OpenAL real do jogo, nunca o microfone ou o áudio do sistema. Apenas o Fabric 1.20.1 tem validação audiovisual atual em execução real. Forge/NeoForge 1.20.1 compartilham o código, mas essa alteração de áudio ainda não foi testada neles. Não presuma suporte a áudio em outras versões ou plataformas. A validação anterior de gravação sem áudio em 27 variantes antecede as últimas alterações no áudio e na mão do jogador.
- O comando `mct client create/launch --width 1920 --height 1080` solicita dimensões explícitas para a janela. Não altere silenciosamente as configurações de janela do usuário. A opção `--record-ffmpeg /absolute/path/to/ffmpeg` configura o codificador no ambiente do jogo. O diagnóstico nunca instala nem baixa binários. Se faltar o FFmpeg, peça ao usuário que instale uma versão com libx264 de uma fonte confiável e reinicie o cliente. A verificação do PATH local pelo diagnóstico não confirma a capacidade do mod em execução.
- A confirmação inicial do codificador ainda não garante a captura de quadros. Verifique se `captured` aumenta e se não aparece nenhum `error`. O estado `starting` pode ser breve demais para ser observado.
- O mod controla a gravação independentemente da conexão da CLI. Comandos avulsos se desconectam normalmente e a gravação continua. Se a comunicação exceder o tempo limite, consulte o estado antes de tentar iniciar a gravação outra vez.
- Use nomes seguros e exclusivos, sem caminhos nem extensões. O mod grava em seu próprio `gameDir/recordings` e nunca sobrescreve arquivos. As gravações ficam fora do diretório `.mct` do projeto. Guarde o `outputPath` retornado após a finalização.
- Antes de encerrar o cliente e o servidor, pare a gravação e confirme `state=stopped` e `finalized=true`. Faça isso também na limpeza após falhas. Arquivos parciais não servem como evidência de uma gravação concluída.
- Informe as três taxas separadamente. O campo `rendererFps` estima a taxa de renderização do jogo, `capturedFps` corresponde ao número de novas amostras do framebuffer dividido pelos segundos de gravação decorridos e `fps` é a taxa de quadros constante (CFR) solicitada para o MP4 de saída. Informe também as dimensões nativas e as contagens de quadros descartados e duplicados. Nunca deduza a taxa de captura de quadros distintos a partir da taxa do contêiner indicada pelo ffprobe. Por padrão, a saída não tem áudio. Quando o áudio for solicitado, informe também a disponibilidade, as contagens reais de amostras, os quadros descartados ou de preenchimento, os erros e a presença da faixa final.
- Examine visualmente o MP4 finalizado. Se houver ffprobe, use `record view --probe` ou `ffprobe -v error -show_streams -show_format -of json <outputPath>` para confirmar H.264, dimensões, duração e ausência de áudio por padrão ou AAC estéreo a 48 kHz no protótipo opcional. A presença da faixa não comprova conteúdo audível nem sincronização. Verifique separadamente o conteúdo e o momento dos eventos. O teste na nuvem com saída de áudio nula não permite afirmar que houve reprodução em alto-falantes ou verificação por escuta. Se o caminho no computador que executa o jogo estiver inacessível, faça a revisão nesse computador.
- Para uma compilação local ou ainda não publicada, use a CLI fornecida e coloque o JAR compilado exatamente correspondente em `gameDir/mods` com o cliente parado. Atualize a origem em `env.MCT_CLIENT_MOD_JAR` se o inicializador for restaurar uma cópia antiga. Instalar pelo registro ou criar uma nova instância sem o artefato local pode selecionar uma versão publicada mais antiga do mod.
- Se um mod antigo retornar `RECORDING_UNSUPPORTED`, use uma versão correspondente do mod com suporte a gravação e reinicie o jogo. Atualizar apenas a CLI é insuficiente. Consulte `mct schema` para obter os limites e o protocolo atual. O limite padrão de duração é de 1800 segundos e o máximo absoluto é de 7200 segundos. Há também limites de memória para quadros e de tamanho da saída.

## Limpeza

A menos que o usuário peça explicitamente para manter o ambiente em execução, encerre-o com:

```bash
mct down
```

Ou encerre os componentes individualmente:

```bash
mct client stop <client>
mct server stop <server>
```

Sempre faça a limpeza após falhas também. Clientes antigos ainda ativos, portas ocupadas e entradas obsoletas em `~/.mct/state` são causas comuns de falsas falhas.

O comando `mct down` encerra os processos, mas mantém os mundos e bancos de dados em disco. Eles ficam no diretório `run/` do projeto. Remover `run/<name>` ou o projeto inteiro apaga esses dados. Nada específico do projeto fica em `~/.mct`. O diretório `~/.mct` armazena os downloads e clientes compartilhados. O comando `mct cache clean` informa o que pode liberar (ambientes de execução que nenhum cliente usa e o antigo cache de JARs de servidor). A opção `--clients-idle 30d` inclui clientes sem uso há pelo menos esse período, e `--yes` efetua a exclusão.

## Armadilhas comuns

- Clientes de teste usam contas offline. Todo servidor de entrada do ambiente de teste precisa de `online-mode=false`. Caso contrário, `server start` se recusa a iniciar.
- Os jogadores de teste geralmente precisam de privilégios de operador (OP) para os comandos de preparação (`mct server exec "op <player>"`).
- Quando plugins substituírem nomes de comandos, use comandos vanilla com namespace, como `minecraft:enchant`.
- Não altere diretamente o NBT `SelectedItem` de um jogador ativo. Use `/give`, a interface do plugin ou entidades de item.
- Reinicie o servidor depois de substituir o JAR de um plugin. Nunca troque JARs com o servidor em execução.
- O servidor recria `latest.log` a cada inicialização, invalidando cursores da execução anterior. Obtenha um cursor novo após reiniciar.
- O comando `mct screenshot` é mais lento que as consultas de estado. Em cenas movimentadas, defina `--timeout` explicitamente.

## Referência

Consulte `commands.md` para ver as tabelas de comandos e exemplos de baixo nível. Em caso de divergência com qualquer referência escrita, siga `mct schema`.
