# Inspeção temporal e limites dos detectores

No PowerShell, substitua `<skill>` pelo diretório da skill antes de executar os comandos. Se houver espaços, coloque o caminho completo do script entre aspas. Use uma pasta nova com uma cópia de `entrega.mp4`.

```powershell
python <skill>/scripts/scan.py entrega.mp4 --minimum 0.25
ffmpeg -n -i entrega.mp4 -ss 00:00:02.200 -t 0.4 -fps_mode passthrough frame-%04d.png
ffmpeg -n -i entrega.mp4 -ss 2 -t 1 -vn -c:a pcm_s16le trecho.wav
```

Os filtros indicam candidatos com base no relógio do fluxo. Em gravações longas recorte janelas com sobreposição, registre o deslocamento e preserve os PTS. Decodificar o arquivo inteiro é diferente de rever toda a animação. A contagem de pixels pretos pode incluir fades. Silêncio pode ser pausa. Pico próximo de 0 dBFS pede conferir forma de onda e distorção audível. Dois quadros iguais podem ser uma pose sustentada.

- Cadência — compare deltas de PTS, duração e número de quadros. Em panorâmica, siga contornos em quadros consecutivos e diferencie trepidação da câmera, cintilação da luz e aliasing de padrões finos. Use recortes 1:1 para ringing, blocos e banding.
- Corpo — compare centro de massa e trajetória das juntas, contato do pé com ponto fixo do chão, volume, oclusão e penetração em poses extremas. Uma câmera em movimento exige referência de cena.
- Som — procure caudas truncadas, estalos e deriva entre transientes e ação no começo e fim. Verifique cada idioma e canal importante. Faça leitura em tamanho de destino para legendas, tipografia, margens e tempo em tela.
- Reteste — confirme desaparecimento do defeito e preservação da intenção nos dois lados da emenda. [Filtros FFmpeg](https://ffmpeg.org/ffmpeg-filters.html)
