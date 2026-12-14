---
name: skill-router
description: "Escolha o fluxo mínimo quando há várias especialidades plausíveis, dependências ou risco desigual. Dispense a triagem para ajustes óbvios."
---

# Seleção de skills

Use só as descrições já oferecidas pelo runtime. Se há uma tarefa inequívoca, comece direto. A skill orienta uma decisão, não intercepta prompts, ativa hooks ou importa outras skills.

- Confira o estado relevante (diff local, falha observada, teste e ferramentas disponíveis). Uma alteração local reversível com causa clara pede um teste focado. Em causa incerta, reproduza e isole a primeira divergência antes de ampliar o escopo.
- Identifique o que pode quebrar, quem seria afetado e quanto custa reverter. Migrações, concorrência, dados únicos ou APIs compartilhadas justificam evidência negativa, ensaio de reversão e revisão orientada a risco.
- Use um especialista se mudar a ação ou a qualidade da prova. Só carregue o próximo ao surgir uma lacuna, respeite invocações explícitas e mantenha a lista de leituras já feitas. Se um recurso faltar, reduza a alegação ao que conseguiu observar.

[Decisões com dependências e sinais de parada](references/field.md)

**Exemplo** — Escolha como validar uma alteração de HUD que também afeta o host LAN.
