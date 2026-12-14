# Construção visual

## Escolher pontos de controle

Comece com uma miniatura de dois ou três valores. Imagine a peça como uma massa escura sobre papel. Uma silhueta que exige detalhes internos para ser reconhecida costuma ganhar clareza com mudanças no gesto, no recorte ou no espaço entre formas. Defina onde está o maior contraste e onde o olhar pode descansar.

Em uma figura humana, marque apoio, linha de ação, inclinação de ombros e pelve. Modele caixa torácica e bacia como volumes orientados. Relacione mãos, cotovelos, joelhos e tornozelos por comprimentos em espaço tridimensional. Use a unidade da cabeça como medida específica do personagem. Escorço reduz a projeção, enquanto o segmento anatômico mantém o comprimento. Trace o contorno acompanhando os volumes e confira sobreposições na axila, no pescoço e nos apoios. Em pose estática, confira a projeção do centro de massa sobre a base.

Para uma garça de perfil, localize bico, olho, curva do pescoço, massa peitoral, dobra da asa e pé de apoio. Desenhe o pescoço com variação de espessura ao longo da curva. Agrupe as penas em planos que acompanhem a asa. Teste a silhueta antes das barbas e reflexos. Se houver cenário, mantenha horizonte e pontos de fuga comuns e projete a sombra a partir do pé.

## Passar de eixo a superfície

Em `koi.py`, `Carp.frame` amostra uma Bézier por distância e obtém centro, tangente e raio. Escreva o contorno como `P(s) ± r(s) N(s)`. Para marcas internas, use uma fração do raio ao longo da normal. Se o raio ultrapassar o raio local de curvatura, o contorno pode cruzar a si próprio. Redistribua a curva ou estreite a seção. Posicione olhos e articulações no mesmo sistema local para que acompanhem mudanças do gesto.

Mantenha alças colineares em juntas suaves. Crie uma quebra de tangente onde o desenho pede uma dobra. Um pincel de pressão pode ser um par de contornos com distância variável, unido nas extremidades. Para hachura, varie espaçamento com a luz e oriente as linhas pela seção do volume. Modulação de espessura e densidade costuma comunicar mais que ruído aleatório em todos os vértices.

## Cor e acabamento

Separe sombra própria, sombra projetada e reflexos. Verifique a leitura em cinza antes de aumentar a saturação. Dê mais nitidez ao foco, reduza bordas e contraste em planos distantes. Limite textura ao material correspondente e mantenha a seed fixa entre quadros. Em tamanhos pequenos, examine linhas muito finas, moiré, franjas de alfa e tangências com a borda.

Para um editor vetorial, agrupe partes por função, mantenha o esboço desligável e confira IDs, gradientes e recortes ao reabrir. Para uma peça raster, renderize no tamanho de saída ou maior e inspecione a redução. O [padrão SVG 2](https://www.w3.org/TR/SVG2/paths.html) descreve comandos de trajetória e o tratamento das curvas.
