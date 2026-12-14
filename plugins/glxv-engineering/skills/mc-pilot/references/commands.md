# Referência de comandos do MC Pilot

## Opções globais

```
--human                   Saída legível para pessoas (padrão: JSON)
--project <dir>           Raiz do projeto que contém mct.json (padrão: mct.json mais próximo ao subir a partir do diretório atual)
--profile <name>          Nome do perfil (padrão: defaultProfile em mct.json)
--client <name>           Nome do cliente de destino (obrigatório com vários clientes em execução)
```

## Ciclo de vida do projeto

| Comando | Descrição | Opções principais |
|---|---|---|
| `init` | Cria `mct.json` e `run/` e adiciona `run/` e `.mct/` a `.gitignore` | `--name <name>` |
| `up` | Inicia os backends, depois o proxy e então os clientes, e aguarda a entrada no mundo | `--profile <name>`, `--eula`, `--server-only-ok`, `--skip-client-ready` |
| `down` | Encerra os clientes, o proxy e os servidores de um perfil | `--profile <name>` |
| `use <profile>` | Define o perfil padrão | |
| `info` | Exibe o estado atual do projeto e o estado global | |
| `cache clean` | Libera espaço em disco removendo o cache obsoleto de JARs de servidor e ambientes de execução que nenhum cliente usa (apenas simula sem `--yes`) | `--clients-idle <30d>`, `--yes` |

## server — Execução de servidores a partir de diretórios

Um servidor é um diretório que contém um JAR de servidor. Pode ser `run/<name>/` dentro do projeto ou qualquer outro caminho. O mct inicia, encerra e se comunica com os servidores, mas não os baixa nem configura.

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `start [name]` | Verifica o EULA, online-mode e a porta, inicia o servidor e aguarda até que esteja acessível | `--eula`, `--no-wait`, `--timeout <s>` |
| `stop [name]` | Encerra pelo console (salva os mundos) e força o encerramento se travar | |
| `status [name]` | Exibe o estado de execução, a porta, `logPath` e `logCursor`. Sem nome, lista todos os servidores em `run/` | |
| `exec <command...>` | Executa um comando no console e retorna `output` (linhas de log geradas) e `cursor` | `--server <name>`, `--wait <s>` |

O comando `wait-log --grep <regex> [--server <name>] [--after <cursor>] [--timeout <s>]` aguarda uma linha no log do servidor. Com `--after`, também considera linhas gravadas antes da chamada. Por isso, passe o `cursor` de `server exec` ou `server status`. Se o tempo limite expirar, o comando falha com `TIMEOUT` e mostra as últimas linhas do log.

Com um perfil ativo, é possível omitir o nome do servidor. Nesse caso, o comando usa o primeiro backend do perfil.

## client — Gerenciamento de instâncias de cliente

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `create <name>` | Cria uma instância de cliente | `--version <ver>`, `--loader <fabric\|forge\|neoforge>`, `--ws-port`, `--account` |
| `search` | Pesquisa combinações disponíveis de versão do cliente e loader | `--version <ver>` |
| `launch [name]` | Inicia uma instância de cliente | `--server <addr>`, `--account`, `--headless` |
| `stop <name>` | Encerra uma instância de cliente | |
| `list` | Lista todas as instâncias de cliente e seus estados | |
| `wait-ready [name]` | Aguarda a conexão do WebSocket do cliente e a entrada do jogador no mundo | `--timeout <seconds>`, `--no-world-check` |
| `reconnect` | Reconecta o cliente ao servidor | `--address` |
| `respawn` | Faz o jogador renascer após morrer (envia um pacote de renascimento C2S) | |

Com um perfil ativo, é possível omitir o nome do cliente. Nesse caso, o comando obtém o nome a partir do perfil.

O comando `client respawn` é uma alternativa confiável quando o mixin de renascimento automático da DeathScreen não atua. Retorna `{ requested, wasDead, wasOnDeathScreen }`.

## chat — Chat e comandos do servidor

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `send <message>` | Envia uma mensagem de chat (sempre pelo cliente) | |
| `command <command>` | Executa um comando. O roteamento automático padrão usa o contexto de um jogador real quando disponível e a entrada padrão do servidor quando necessário ou solicitado explicitamente. | `--via <auto\|server\|client>`, `--server <name>` |
| `history` | Obtém o histórico do chat | `--last <n>` |
| `wait` | Aguarda uma mensagem que corresponda a um padrão | `--match <pattern>`, `--timeout <seconds>` |
| `last` | Obtém a última mensagem do chat | |

Por padrão, `chat command` usa `--via auto`. No uso normal do projeto, dá preferência a um jogador real como remetente por meio do cliente. Assim, comandos com seletores como `@s` e comandos de plugins que exigem o contexto do jogador funcionam sem opções adicionais. Quando precisar explicitamente do comportamento do console, passe `--via server` ou use `server exec`.

## move — Controle de movimento

| Subcomando | Descrição |
|---|---|
| `to <x> <y> <z>` | Move o jogador em linha reta até as coordenadas (limite de 30 s) |
| `forward <blocks>` | Avança |
| `back <blocks>` | Recua |
| `left <blocks>` | Move para a esquerda |
| `right <blocks>` | Move para a direita |
| `jump` | Pula uma vez |
| `sneak <on\|off>` | Ativa ou desativa o movimento agachado |
| `sprint <on\|off>` | Ativa ou desativa a corrida |

## look — Controle da câmera e da direção do olhar

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `at <x> <y> <z>` | Olha para as coordenadas | |
| `entity` | Olha para uma entidade | `--nearest`, `--type <type>` |
| `set` | Define diretamente o ângulo da câmera | `--yaw <deg>`, `--pitch <deg>` |

## position — Consulta de posição

| Subcomando | Descrição |
|---|---|
| `get` | Obtém a posição atual do jogador (x, y, z) |

## rotation — Consulta da direção do olhar

| Subcomando | Descrição |
|---|---|
| `get` | Obtém a direção atual do olhar (yaw, pitch) |

## block — Interação com blocos

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `break <x> <y> <z>` | Quebra um bloco | |
| `place <x> <y> <z>` | Coloca o bloco que o jogador segura | `--block <type>` |
| `interact <x> <y> <z>` | Clica com o botão direito em um bloco (abre baús, portas etc.) | |
| `get <x> <y> <z>` | Consulta os dados do bloco nas coordenadas | |

## entity — Interação com entidades

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `attack` | Ataca uma entidade | `--nearest`, `--type <type>` |
| `interact` | Clica com o botão direito em uma entidade | `--nearest`, `--type <type>` |
| `mount` | Monta em uma entidade | `--nearest`, `--type <type>` |
| `list` | Lista entidades próximas | `--type <type>`, `--radius <r>` |
| `info` | Obtém informações detalhadas da entidade | `--nearest`, `--type <type>` |
| `dismount` | Desmonta do veículo | |
| `steer` | Conduz o veículo que o jogador está montando | opções combináveis |

## inventory — Operações com inventário e itens

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `get` | Obtém todo o conteúdo do inventário | |
| `slot <slot>` | Consulta um slot específico | |
| `held` | Obtém o item que o jogador segura | |
| `hotbar <slot>` | Troca o slot ativo da barra de acesso rápido (0–8) | |
| `drop` | Larga o item que o jogador segura | `--all` |
| `use` | Usa o item que o jogador segura (clique com o botão direito) | |
| `swap-hands` | Troca os itens da mão principal e da mão secundária | |

## gui — Interação com interfaces e contêineres

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `info` | Obtém informações da interface atual (título, tipo, slots) | |
| `snapshot` | Obtém o estado completo da interface com o conteúdo de todos os slots | |
| `slot <slot>` | Consulta um slot específico da interface | |
| `click <slot>` | Clica em um slot da interface | `--button <left\|right\|middle>`, `--shift` |
| `drag` | Arrasta o cursor por vários slots da interface | |
| `close` | Fecha a interface atual | |
| `wait-open` | Aguarda a abertura de uma interface | `--timeout <seconds>` |
| `wait-update` | Aguarda a atualização da interface | `--timeout <seconds>` |
| `screenshot` | Faz uma captura de tela da interface atual | `--output <path>` |

## screenshot

```
mct screenshot --output <path>
```

Faz uma captura de tela e a salva no caminho especificado.

## screen

| Subcomando | Descrição |
|---|---|
| `size` | Obtém as dimensões da tela |

## hud — Consultas aos elementos do HUD

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `scoreboard` | Obtém o placar lateral | |
| `tab` | Obtém a lista de jogadores exibida com Tab | |
| `bossbar` | Obtém as barras de chefe | |
| `actionbar` | Obtém o texto da barra de ação | |
| `title` | Obtém o título e o subtítulo atuais | |
| `nametag` | Obtém informações da etiqueta de nome de um jogador | `--player <name>` |

## status — Consultas ao estado do jogador

| Subcomando | Descrição |
|---|---|
| `health` | Obtém vida e fome (inclui `isDead`, `awaitingRespawn`, `onDeathScreen`, `deathCount`, `recentDeaths`) |
| `effects` | Obtém os efeitos de poção ativos |
| `experience` | Obtém o nível e o progresso de XP |
| `gamemode` | Obtém o modo de jogo atual |
| `world` | Obtém informações do mundo atual |
| `all` | Obtém todos os dados de estado de uma vez |

Estrutura da resposta de `status health`:
```json
{
  "health": 0.0, "maxHealth": 20.0, "food": 20, "saturation": 0.0, "absorption": 0.0,
  "isDead": true, "awaitingRespawn": true, "onDeathScreen": true,
  "deathCount": 2,
  "recentDeaths": [{"timestamp": "...", "message": "...", "x": 0, "y": 0, "z": 0}]
}
```
Confira `awaitingRespawn` para detectar se um jogador ficou preso no estado de morte. Nesse caso, execute `mct client respawn`.

## sign — Operações com placas

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `read <x> <y> <z>` | Lê o texto da placa | |
| `edit <x> <y> <z>` | Edita o texto da placa | `--lines <line1> <line2> <line3> <line4>` |

## book — Operações com livro e pena

O jogador precisa estar segurando um livro em que possa escrever.

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `read` | Lê o conteúdo do livro | |
| `write` | Escreve páginas do livro | `--pages <page1> <page2> ...` |
| `sign` | Assina e fecha o livro | `--title <title>` |

## resourcepack — Operações com pacotes de recursos

| Subcomando | Descrição |
|---|---|
| `status` | Obtém o estado do pacote de recursos |
| `accept` | Aceita o pacote de recursos pendente |
| `reject` | Recusa o pacote de recursos pendente |

## combat — Sequências de ações de combate

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `kill` | Ataca o alvo até ele morrer | `--nearest`, `--type <type>` |
| `engage` | Aproxima-se e ataca uma vez | `--nearest`, `--type <type>` |
| `chase` | Persegue o alvo sem atacar | `--nearest`, `--type <type>` |
| `clear` | Elimina todas as entidades do tipo indicado dentro do raio | `--type <type>`, `--radius <r>` |
| `pickup` | Recolhe itens soltos nas proximidades | `--radius <r>` |

## craft — Receita na bancada de trabalho

```
mct craft --recipe '[[null,"diamond",null],[null,"stick",null],[null,"stick",null]]'
```

Antes, abra a bancada de trabalho com `block interact <x> <y> <z>`. Em novas automações, use uma matriz 3×3 organizada por linhas. O comando posiciona os materiais, fabrica o item e move o resultado para o inventário automaticamente.

## anvil — Renomeação na bigorna

```
mct anvil --slot <inventory-slot> --name "New Name"
```

Antes, abra a bigorna com `block interact <x> <y> <z>`.

## enchant — Mesa de encantamentos

```
mct enchant --option <0|1|2>
```

Antes, abra a mesa de encantamentos com `block interact`. Coloque manualmente o item e o lápis-lazúli usando `gui click` antes de encantar. A opção 0 corresponde à posição superior, 1 à central e 2 à inferior.

## trade — Trocas com aldeões

```
mct trade --index <trade-index>
```

Antes, abra a interface de trocas com `entity interact --nearest --type villager`. Use `gui snapshot` para examinar as trocas disponíveis.

## wait — Espera e sincronização

```
mct wait <seconds>
mct wait --ticks <n>
mct wait --until-health-above <value> --timeout <seconds>
mct wait --until-gui-open --timeout <seconds>
mct wait --until-on-ground --timeout <seconds>
```

## input — Entrada direta de mouse e teclado

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `click <x> <y>` | Clica nas coordenadas da tela | `--button <left\|right\|middle>` |
| `double-click <x> <y>` | Dá um clique duplo nas coordenadas da tela | |
| `mouse-move <x> <y>` | Move o mouse até as coordenadas | |
| `drag <fromX> <fromY> <toX> <toY>` | Realiza um arrasto com o mouse | `--button` |
| `scroll <x> <y>` | Rola nas coordenadas | `--delta <n>` |
| `key` | Envia uma entrada de teclado | |
| `type <text>` | Digita texto no campo em foco | |
| `mouse-pos` | Obtém a posição atual do mouse | |
| `keys-down` | Obtém as teclas mantidas pressionadas | |


## record — Gravação nativa de vídeo pelo mod

Todos os comandos atuam no cliente em execução selecionado por `--client`, pelo perfil ou pela seleção padrão. Não é necessário ter um projeto nem estar em um mundo. Por padrão, o mod gera um MP4 H.264 sem áudio a partir dos pixels nativos dos quadros renderizados. Nunca usa captura do sistema operacional.

| Subcomando | Descrição | Opções principais |
|---|---|---|
| `start [name]` | Inicia uma gravação exclusiva controlada pelo mod | `--width 1920`, `--height 1080`, `--fps 30`, `--max-duration 1800`, `--timeout` |
| `stop` | Para a gravação e aguarda a finalização do codificador | `--timeout` (pelo menos 60 s por padrão) |
| `status` | Exibe a capacidade do mod, a disponibilidade do codificador, o estado e as métricas reais de captura | `--timeout` |
| `list` | Lista os vídeos finalizados em `gameDir/recordings` do cliente | `--timeout` |
| `view <name>` | Fornece a URL verificada do arquivo local ou orientações se o caminho no host estiver inacessível | `--probe` (somente se o ffprobe já estiver disponível) |
| `doctor` | Verifica a identidade do FFmpeg disponível no ambiente local da CLI e o suporte a libx264, sem instalar nada | `--ffmpeg <executable>` |

Ao iniciar a gravação, informe a largura e a altura em pixels nativos. Ambas devem coincidir com o framebuffer e ser pares, nos intervalos de 2–7680 × 2–4320, respeitando também o limite de memória dos quadros. A taxa pode variar de 1 a 120 fps e a duração de 1 a 7200 segundos. Não existem opções de comando para caminho de saída, backend, título da janela, execução do codificador ou áudio. Os nomes só podem conter letras e dígitos ASCII, sublinhado e hífen. Devem começar com letra ou dígito, ter no máximo 80 caracteres e não podem ser nomes de dispositivos do Windows. Não inclua a extensão `.mp4` nem diretórios.

Configure explicitamente o tamanho da janela com `client create` ou `client launch --width 1920 --height 1080` e o codificador com `--record-ffmpeg /absolute/path/to/ffmpeg`. As configurações de criação persistem. As opções de inicialização substituem os valores apenas nessa execução. O inicializador repassa `MCT_RECORD_FFMPEG` como `-Dmct.record.ffmpeg=...`. Na ausência dessa variável, o mod usa seu próprio PATH. Reinicie o jogo após alterar a configuração do codificador.

Para ativar o protótipo opcional de áudio do jogo no Minecraft 1.20.1, defina o **argumento da JVM do jogo** `-Dmct.record.audio=true` antes da inicialização. Esse argumento não é uma opção do comando `record`. Use `client create/launch --no-mute` quando quiser som audível no jogo. O protótipo grava a mixagem OpenAL real do jogo em AAC estéreo a 48 kHz, nunca o microfone ou o áudio do sistema. Só o Fabric 1.20.1 tem validação atual de compilação completa e de áudio em execução real. Forge/NeoForge 1.20.1 compartilham o código, mas ainda não foram testados com essa alteração. A validação anterior de vídeo sem áudio em 27 variantes antecede as últimas alterações no áudio e na mão do jogador. Se o áudio solicitado estiver indisponível, a operação falha. O campo `audioCapture.enabled` indica que a captura está inscrita para receber áudio. Os campos `audio` e `audioCapture.trackPresent` só passam a ser verdadeiros após a finalização bem-sucedida. Examine as contagens de amostras, os erros e a correspondência com os eventos reais. Os metadados do fluxo não comprovam conteúdo audível, sincronização nem reprodução em alto-falantes.

A captura continua após o retorno de `record start`. Pare a gravação antes da limpeza e exija `state=stopped` e `finalized=true` antes de examinar `outputPath`. Uma saída com taxa de quadros constante (CFR) de `fps=30` pode conter quadros duplicados. Para relatar resultados fiéis, use `capturedFps` (novas amostras do framebuffer divididas pelos segundos decorridos), `captured`, `encoded`, `duplicate`, `dropped`, `sourceWidth` e `sourceHeight`. O campo `rendererFps` estima a taxa de renderização do jogo e é distinto de `capturedFps` e da taxa constante solicitada em `fps`. A gravação continua durante desconexões normais do WebSocket. Se uma falha de comunicação deixar o resultado incerto, consulte o estado antes de qualquer nova tentativa de iniciar a gravação.
