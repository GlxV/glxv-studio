# Atribuição de Superpowers

O núcleo GLXV Engineering em português adapta as onze skills locais derivadas de [Superpowers](https://github.com/obra/superpowers), de Jesse Vincent. A comparação usou o [código da tag v5.0.7](https://github.com/obra/superpowers/tree/1f20bef3f59b85ad7b52718f822e37c4478a3ff5/skills) e a cópia do plugin Codex 6.3.0 identificada localmente por `31d70cc1`.

Copyright (c) 2025 Jesse Vincent. A [licença MIT original](Superpowers-MIT.txt) acompanha estas adaptações. Preserve o aviso e o texto integral da licença ao redistribuir as partes correspondentes.

## Abrangência

- `brainstorming`, `writing-plans`, `executing-plans` e `verification-before-completion` incorporam técnicas de desenho, planejamento, retomada e verificação.
- `systematic-debugging` e `test-driven-development` adaptam o rastreamento de causa, espera por condição, detecção de resíduos e desenho de testes. Os ensaios de instruções aproveitam princípios de `writing-skills`.
- `subagent-driven-development`, `requesting-code-review` e `receiving-code-review` integram técnicas de revisão e os critérios de `dispatching-parallel-agents`.
- `using-git-worktrees` e `finishing-a-development-branch` aproveitam as práticas de isolamento, reconhecimento do checkout e integração.
- Os três auxiliares `compare.cjs`, `find_polluter.py` e `coordination.py` foram reimplementados para este pacote. Recuperam funções do companheiro visual, de `find-polluter.sh` e dos utilitários `sdd-workspace`, `task-brief` e `review-package`.

A seleção proporcional e a consulta às ferramentas disponíveis substituem a ativação geral de `using-superpowers`. Os arquivos de configuração de outras plataformas, a identidade visual original, os hooks e os processos de inicialização do Superpowers não fazem parte desta distribuição.
