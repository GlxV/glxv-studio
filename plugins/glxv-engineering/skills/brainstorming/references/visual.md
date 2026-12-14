# Comparação local de protótipos visuais

Use quando a escolha depender daquilo que o usuário verá, como densidade do HUD, hierarquia, diagrama ou posição de controles. Se já houver uma prévia adequada no ambiente, prefira-a. Para rascunhos novos, mantenha a mesma escala e conteúdo entre opções. Indique a diferença em discussão. Em uma decisão conceitual basta texto.

## Exemplo de sessão

Para comparar uma barra lateral com uma faixa superior, escreva dois arquivos HTML UTF-8 de confiança em uma pasta de trabalho autorizada. Cada um deve funcionar sozinho, com estilos locais no próprio documento e imagens incorporadas como dados, se necessárias. Evite scripts, navegação, links e recursos remotos. Não use dados privados. A prévia exibe cada documento em um iframe isolado sem scripts.

Com Node.js 20+ instalado, use o [comparador](../scripts/compare.cjs). No PowerShell, `$skill` aponta para esta skill.

```powershell
node "$skill/scripts/compare.cjs" ".\rascunhos\lateral.html" ".\rascunhos\topo.html"
```

1. Inicie apenas quando a visualização local for pertinente e permitida. O processo em primeiro plano escuta em `127.0.0.1` numa porta temporária. A primeira linha JSON traz a URL privada da sessão. Use-a apenas na máquina local. Evite incluí-la em relatórios e logs compartilhados.
2. Abra a prévia local no navegador autorizado. As letras A a D seguem a ordem dos arquivos. Registre a correspondência. Edite um arquivo para atualizar a tela. Uma nova revisão invalida a escolha antiga.
3. A escolha gera uma linha JSON `choice` na saída do processo, com letra, horário e revisão. Use o último evento da versão pertinente como preferência visual. Confirme pelo diálogo se o usuário escolheu outro caminho. Uma seleção não autoriza publicar nem alterar escopo.
4. Encerre a sua sessão com Ctrl+C ou pelo controle do processo iniciado. Ela também expira em 20 minutos. Os eventos não são gravados pelo script. Se a decisão precisar persistir, registre só a alternativa e a justificativa.

São aceitos dois a quatro arquivos `.html` de até 512 KiB cada. Verifique caminhos, codificação e possíveis links recusados. Se a sessão parar ou o navegador não alcançar o loopback, use uma prévia estática autorizada ou descreva a diferença. Não amplie o endereço de escuta. A comparação serve para decidir o desenho. Valide o comportamento no aplicativo real.
