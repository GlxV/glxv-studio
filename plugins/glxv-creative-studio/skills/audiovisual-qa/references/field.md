# Inspeção temporal e limites dos detectores


```powershell
python <skill>/scripts/scan.py entrega.mp4 --minimum 0.25
ffmpeg -n -i entrega.mp4 -ss 00:00:02.200 -t 0.4 -fps_mode passthrough frame-%04d.png
ffmpeg -n -i entrega.mp4 -ss 2 -t 1 -vn -c:a pcm_s16le trecho.wav
```

Os filtros indicam candidatos com base no relógio do stream. Em gravações longas recorte janelas com sobreposição, registre o deslocamento e preserve os PTS. Conferir o arquivo inteiro por decode é diferente de rever toda a animação. A contagem de pixels pretos pode incluir fades. Silêncio pode ser pausa. Pico próximo de 0 dBFS pede conferir forma de onda e distorção audível. Dois frames iguais podem ser uma pose sustentada.

- Cadência — compare deltas de PTS, duração e número de frames. Em panorâmica, siga contornos em quadros consecutivos e diferencie jitter de câmera, flicker de luz e aliasing de padrões finos. Use crops 1:1 para ringing, blocos e banding.
- Corpo — compare centro de massa e trajetória das juntas, contato do pé com ponto fixo do chão, volume, oclusão e penetração em poses extremas. Uma câmera em movimento exige referência de cena.
- Som — procure caudas truncadas, estalos e deriva entre transientes e ação no começo e fim. Verifique cada idioma e canal importante. Faça leitura em tamanho de destino para legendas, tipografia, margens e tempo em tela.
- Reteste — confirme desaparecimento do defeito e preservação da intenção nos dois lados da emenda. [Filtros FFmpeg](https://ffmpeg.org/ffmpeg-filters.html)
