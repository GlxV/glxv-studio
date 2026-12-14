# Cena e renderização

## Executar a miniatura no PowerShell do Windows

A partir da pasta da skill, use um Blender 4.5 LTS já verificado. Ajuste `$bl` ao ambiente. Os caminhos de saída são relativos ao diretório de trabalho. Escolha diretórios novos, fora da instalação da skill.

```powershell
$bl = (Get-Command blender -CommandType Application -ErrorAction Stop).Source
& $bl --version
$flags = @('-b','--factory-startup','--disable-autoexec','--offline-mode','--python-exit-code','2')
$scene = (Resolve-Path '.\scripts\moongarden.py').Path
$test = Join-Path $env:TEMP ('moon-' + [guid]::NewGuid())
& $bl @flags --python $scene -- --out "$test\preview" --width 720 --samples 6 --preview
if ($LASTEXITCODE) { throw 'Falha ao renderizar prévia' }
```

Depois de inspecionar enquadramento e luz, use a mesma seed nas duas passagens.

```powershell
& $bl @flags --python $scene -- --out "$test\master" --width 2160 --samples 64 --seed 218
if ($LASTEXITCODE) { throw 'Verifique o primeiro erro do Blender' }
```

`--` separa os argumentos do script. Defina `--python-exit-code` antes de `--python` para que a exceção chegue ao processo chamador. `--disable-autoexec` restringe automatismos do arquivo aberto. O código passado explicitamente ainda é executado. Falhas depois da exportação podem deixar uma entrega parcial. Confira os três arquivos e execute de novo em uma pasta nova se necessário.

## Construção que admite revisão

- Fixe a escala e o recorte da câmera antes de subdividir. Em projeção ortográfica, ajuste `ortho_scale` e a direção do olhar. Em perspectiva, afaste ou aproxime a câmera para mudar as relações entre planos, depois ajuste a lente para reenquadrar. Em resolução reduzida, procure contornos que se tocam acidentalmente.
- Para sólidos repetidos, componha posições e índices em lotes com `mesh.from_pydata` e um objeto por conjunto editável. Para repetição interativa, use Geometry Nodes. Exponha densidade, escala e seed com `node_group.interface.new_socket`. Ligue pontos a `Instance on Points`, varie rotação e escala por ID estável, realize instâncias apenas quando o consumidor precisar de malha explícita. Verifique se o domínio do atributo sobrevive à conversão.
- Ao varrer um perfil por uma curva, transporte o eixo anterior projetando-o no plano normal à nova tangente. Trate trechos de comprimento zero e inversões antes de calcular o produto vetorial. Inspecione normais, vértices duplicados e a costura em curvas fechadas. No exemplo, `Part` separa conjuntos e `tube` atende trechos regulares.
- Para valores RGB de paleta, converta sRGB para linear antes de preencher os sockets de cor. Reserve dados sem transformação de cor para máscaras, normais e rugosidade. Combine uma fonte ampla para ler volumes com uma luz de recorte. Verifique altas luzes e material escuro sob o mesmo gerenciamento de cor. Uma emissão pequena pode precisar de uma luz local para iluminar o entorno.
- Se a prévia estiver escura, confira câmera ativa, visibilidade, escala das luzes e exposição antes de aumentar amostras. Em reflexos ruidosos, teste a área das fontes, rugosidade e redução de ruído com um recorte. Compare a composição ligada e desligada. Para desempenho, separe preparação da geometria, renderização, redução de ruído e gravação. Grave a versão e o dispositivo medidos.

O exemplo usa Cycles em CPU, composição com brilho e uma câmera ortográfica. Alterar `--seed` varia distribuição de flores, pedras e partículas. Para outra direção de arte, adapte uma cópia das funções de construção, dos materiais e da câmera.
