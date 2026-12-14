---
name: audiovisual-qa
description: "Localize defeitos visuais e sonoros com timestamps, valide integridade e diferencie inspeção amostral de reprodução contínua."
---

# Inspeção audiovisual

Defina entrega, FPS pretendido e eventos sincronizáveis. Se a sessão realmente aceitar vídeo com áudio, use o arquivo compatível. Caso contrário, combine decodificação local, análise temporal e amostras densas perto dos eventos. Declare se viu quadros, ouviu trechos ou assistiu ao fluxo completo. A identificação do modelo não comprova acesso ao vídeo.

Execute [scan.py](scripts/scan.py) para triagem de quadros pretos, congelamento, silêncio e possível saturação digital nas primeiras faixas de vídeo e áudio. Compare alertas com pausas intencionais e movimento esperado. Registre tempo, evidência, gravidade, possível causa e correção. Se couber no pedido, renderize de novo e repita tanto o trecho quanto a validação final.

[Inspeção temporal e limites dos detectores](references/field.md)

**Exemplo** — Investigue um congelamento no meio da animação e áudio que termina antes do vídeo.
