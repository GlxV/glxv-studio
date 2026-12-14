---
name: ffmpeg-engineering
description: "Converta, repare ou empacote mídia com controle de qualidade, cor, timestamps e sincronismo usando FFmpeg e FFprobe."
---

# FFmpeg e FFprobe

Verifique o caminho e a versão do par instalado. Inspecione contêiner, fluxos, base de tempo, rotação, início, duração, tags de cor, disposição de áudio e legendas antes de escolher o comando. Preserve a entrada e trabalhe em saída nova com `-n`. Se o destino aceita os codecs e não há filtro, prefira remux. Corte por cópia pode depender de quadro-chave.

Mapeie as trilhas explicitamente. Use [inspect_media.py](scripts/inspect_media.py) para inventário, decodificação integral de vídeo e áudio e análise opcional de PTS. Compare o resultado com a intenção, incluindo sincronia em dois pontos distantes, orientação, cor e tamanho em bytes. Guarde stderr e rejeite saída truncada. Decodificar localmente não prova aceitação pela plataforma.

[Decisões de codificação e comandos para Windows](references/field.md)

**Exemplo** — Confira se este MOV pode virar MP4 sem recodificar e verifique a saída.
