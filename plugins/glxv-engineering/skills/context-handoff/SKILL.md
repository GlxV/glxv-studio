---
name: context-handoff
description: "Transfira um trabalho inacabado entre sessões, agentes ou modelos com evidências e um ponto de retomada verificável."
---

# Continuidade entre sessões

Registre o menor estado que permita repetir a próxima decisão. Preserve restrições do usuário, trabalho prévio alheio, alternativas rejeitadas com motivo e o que ainda está incerto. Diferencie resultado observado de intenção. Aponte para arquivos em vez de duplicar código. Evite dados sensíveis e registros privados.

Na retomada, compare checkout, revisão, alterações locais e hashes do material essencial. Preserve também as alterações em arquivos não rastreados. Se divergirem, reconcilie antes de executar comandos antigos. Para um checkpoint portátil de arquivos selecionados, use [checkpoint.py](scripts/checkpoint.py) no diretório do projeto.

[Formato e recuperação de um checkpoint](references/field.md)

**Exemplo** — Prepare a retomada da investigação do bug de áudio com a revisão testada e o próximo experimento.
