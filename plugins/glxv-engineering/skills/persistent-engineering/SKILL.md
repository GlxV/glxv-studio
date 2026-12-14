---
name: persistent-engineering
description: "Conduza trabalhos longos, retomáveis ou em Persistent Mode com critérios mensuráveis, reavaliação e encerramento."
---

# Execução prolongada

Defina resultado observável, limites e condição de parada. Comece por uma fatia que teste a maior incerteza. Em cada marco registre estado recuperável, mudança de hipótese, evidência e próxima decisão. Verifique a integração antes de ampliar a execução.

Se repetir uma falha, identifique qual nova informação uma próxima tentativa pode trazer. Sem progresso, mude a variável decisiva ou isole o bloqueio e avance nas partes independentes. Em operações não idempotentes confira o efeito anterior antes de repetir. Finalize quando o critério estiver satisfeito ou quando o restante depender de autorização ou recurso indisponível.

[Recuperação e limites do ambiente de execução](references/field.md)

**Exemplo** — Retome este lote de conversões, processe só os trechos pendentes e pare quando todos forem decodificados com sucesso.
