# Camadas, tempo e validação

## Reproduzir no Windows

Na pasta da skill, use Python com NumPy e PySide6 6.10 ou superior. A API [QPainterPath](https://doc.qt.io/qt-6/qpainterpath.html) ganhou `trimmed` e `setCachingEnabled` em 6.10. O exemplo usa QImage em memória, sem abrir janelas. Para vídeo, localize uma distribuição confiável de FFmpeg com libx264 e FFprobe.

```powershell
python -B -c "import numpy, PySide6; print(numpy.__version__,PySide6.__version__)"
Get-Command ffmpeg,ffprobe
$job = Join-Path $env:TEMP ('carpas-' + [guid]::NewGuid())
python -B .\scripts\koi.py --out "$job\preview" --width 800 --still-only
if ($LASTEXITCODE) { throw 'Prévia incompleta' }
python -B .\scripts\koi.py --out "$job\master" --width 2400 --video-width 1440 --fps 24 --seed 334
if ($LASTEXITCODE) { throw 'Exportação incompleta' }
python -B .\scripts\check_replay.py "$job\master\Duas-correntes.mp4" --seed 334
if ($LASTEXITCODE) { throw 'O vídeo divergiu da reprodução' }
```

O caminho do executável também pode ser informado com `--ffmpeg` e, na validação, `--ffprobe`. Para testar rápido, use vídeo de largura 400 a 8 fps. Em proporção 4:5, largura múltipla de 8 mantém as duas dimensões pares. Use destinos novos. Havendo falha na codificação, o SVG e o PNG já gravados podem ser examinados separadamente.

## Adaptar o registro de desenho

Em uma cópia de trabalho junto de `drawbook.py`, este fragmento cria um estudo vetorial mínimo. O traço de construção permanece acessível no grupo oculto.

```python
from drawbook import Book, curve, oval
book = Book(600, 600, "#102136")
book.layer("Estudo", 1, draft=True)
book.add(oval(300, 300, 170), None, "#67B3AF", 2)
book.layer("Linha", 2, trace=True)
book.add(curve((130, 300), (245, 85, 355, 515, 470, 300)), None, "#FFCE82", 6)
book.layer("Luz", .5)
book.add(oval(300, 300, 20), "#FFECD2")
book.svg("estudo.svg")
```

`Book.add` recebe trajetória, preenchimento, tinta, espessura, opacidade, recorte e peso de tempo. Preenchimento pode ser uma cor ou `(x1,y1,x2,y2,cor1,cor2,...)`. O peso `cost` redistribui o tempo dentro de uma camada. Use rascunho, uma ou mais camadas de contorno com `trace=True` e depois uma camada normal para levantar as guias. Reserve nomes únicos válidos como IDs de SVG e destinos livres para o código de baixo nível.

Em `Book.frames`, linhas crescem segundo o comprimento percorrido, manchas entram como operações inteiras, e o quadro final fica visível por 1,75 s. Distribua o tempo onde o espectador precisa entender uma decisão. Se uma mancha surge depressa demais, divida-a em pinceladas orientadas pela forma. Um recorte que desliza sobre uma arte pronta deve ser descrito como revelação. Para documentar uma sessão humana, preserve o registro real e seus tempos.

## Interpretar a prova

O gerador compara o último quadro bruto com o redesenho das camadas permanentes na mesma resolução. O PNG recebe granulação de impressão separada. O SVG contém vetores e recortes, e o vídeo usa o desenho limpo para evitar cintilação.

`check_replay.py` regenera o exemplo com a semente indicada, decodifica o MP4 como BGRA e compara os canais de cor numa grade móvel de 5 × 5, amostrando 1 pixel por célula em cada quadro. Testa resolução, formato, quantidade de quadros e desvio médio de cor. O limite padrão de 5 em 255 serve a este exemplo. Uma mudança de paleta, ordem ou semente exige atualizar a referência. O teste não mede qualidade artística nem detecta todo erro localizado.

Se houver pausas, confira pesos, operações de preenchimento consecutivas e a pausa final prevista. Se a cor mudar no MP4, verifique matriz, faixa e conversão na leitura. Se houver imagem cortada ou bytes deslocados, confira [parâmetros do rawvideo](https://ffmpeg.org/ffmpeg-formats.html#rawvideo) e a ordem dos canais. A implementação usa a disposição BGRA de `Format_RGB32` no Windows x64.
