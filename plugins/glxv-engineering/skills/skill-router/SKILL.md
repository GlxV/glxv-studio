---
name: skill-router
description: "Escolha o fluxo mínimo quando especialidades se sobrepõem, há dependências ou riscos diferentes. Dispense a triagem para ajustes óbvios."
---

# Seleção de skills

Use nomes e caminhos oferecidos pela sessão. As descrições podem estar ausentes. Respeite menções explícitas. Este guia não intercepta pedidos, executa outras skills ou impõe uma sequência.

Identifique a próxima incerteza que muda o resultado. Confira diff, ferramentas, ambiente de teste e custo de reversão. Uma edição reversível de causa clara pede verificação focada. Para uma regressão inexplicada, reproduza a primeira divergência. Em migrações, concorrência ou estado compartilhado, considere controle negativo, ensaio de reversão ou revisão independente.

Consulte outra especialidade só se mudar a próxima ação ou a evidência. Reaproveite decisões e evite roteamento recursivo. Se faltar um recurso, limite a conclusão. Acompanhe o idioma do usuário independentemente do pacote.

[Decisões com dependências e sinais de parada](references/field.md)

**Exemplo** — Escolha como validar uma alteração de HUD que afeta o anfitrião LAN.
