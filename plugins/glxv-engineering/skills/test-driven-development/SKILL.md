---
name: test-driven-development
description: Use TDD para implementar comportamento testável, proteger lógica central e corrigir regressões. Adapte a abordagem quando a prova útil depender de integração, imagem ou execução real.
---

# TDD pelo comportamento

Defina qual falha o usuário observaria. Escolha a menor fronteira que a exponha. Para uma refatoração, caracterize primeiro o contrato que já funciona.

1. Escreva um teste focado com resultado calculado de forma independente. Execute e confirme a falha prevista. Se já passar, investigue os dados de teste, a descoberta e o caminho exercitado. Falha de ambiente não comprova a regressão.
2. Faça a menor mudança que satisfaça o contrato. Rode o mesmo teste e os vizinhos relevantes. Explique divergências antes de flexibilizar as asserções.
3. Refatore mantendo os testes verdes. Imagine uma mutação plausível e identifique qual teste a detectaria.

Se o código já existir, preserve o trabalho e procure uma base isolada para demonstrar a diferença. Declare se não observou a falha anterior.

Consulte [exemplos, mocks e efeitos colaterais](references/testes.md) ou [testes de skills por comportamento](references/skills.md) conforme o alvo.
