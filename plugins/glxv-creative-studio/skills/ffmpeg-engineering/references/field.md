# Decisões de codificação e comandos para Windows

No PowerShell, substitua `<skill>` pelo diretório da skill antes de executar os comandos. Se houver espaços, coloque o caminho completo do script entre aspas. Use entradas locais e caminhos de saída livres.

```powershell
Get-Command ffmpeg,ffprobe | Select-Object Name,Source
ffmpeg -version | Select-Object -First 1
ffprobe -v error -show_streams -show_format -of json input.mov
ffmpeg -nostdin -n -i input.mov -map 0:v:0 -map '0:a:0?' -c copy -movflags +faststart remux.mp4
ffmpeg -nostdin -n -i sdr.mkv -map 0:v:0 -map '0:a:0?' -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart review.mp4
python <skill>/scripts/inspect_media.py review.mp4 --pts
```

Os exemplos escolhem o primeiro fluxo de vídeo e o primeiro de áudio, se houver. Reavalie anexos, capas, idiomas, legendas e capítulos antes de excluir fluxos. Para WhatsApp e Discord, confirme o limite atual da conta e teste o destino. Para YouTube preserve o master, a resolução, cadência e cor da origem. H.264 + AAC em MP4 com dimensões pares serve como ponto de partida SDR de distribuição. H.265 ou AV1 pedem suporte de decodificação no destino. Um codificador NVENC listado pode falhar com o driver ou sessão atual. Faça uma amostra e compare artefatos, tamanho e tempo. CRF e CQ não são numericamente equivalentes.

VFR requer examinar deltas de PTS em ordem de apresentação. `avg_frame_rate` diferente de `r_frame_rate` é só um indício. Para manter VFR confira a saída de `-fps_mode passthrough` e a base de tempo do muxer. Para CFR intencional use o filtro `fps` e conte descartes e repetições. Um deslocamento constante sugere atraso inicial, deriva crescente pede conferir relógios, taxa de amostragem e interpretação de FPS. Sincronize por eventos audíveis e visíveis.

Não troque tags HDR por BT.709 sem conversão de transferência, primárias, matriz e faixa. Para HDR → SDR valide tone mapping, profundidade e clipping em monitor adequado. Para um teto rígido estime bits de vídeo por segundo a partir de bytes × 8 / duração, desconte áudio e margem para mux, meça após codificar e ajuste. CRF não garante tamanho. [Manual FFmpeg](https://ffmpeg.org/ffmpeg.html) · [FFprobe](https://ffmpeg.org/ffprobe.html)
