# Matriz de falhas e eficácia dos testes


- Estado concorrente — force a sequência A lê, B invalida, A publica. Use barreiras com limite de tempo e registre a ordem observada. Um bloqueio apenas no escritor pode deixar leitores com duas versões.
- Durabilidade — simule falha no arquivo temporário entre a descarga dos buffers (flush) e a substituição. O último resultado válido deve sobreviver. Confira caminhos de recuperação, repetição e espaço livre.
- Ciclo de vida — repita abrir, cancelar, reabrir. Compare threads, handles, listeners, referências e uso estabilizado após aquecimento. Pico isolado de RAM não comprova vazamento.
- Teste com aprovação suspeita — em cópia isolada introduza a falha conhecida. Verifique se a asserção falha pela causa certa, incluindo tarefas ignoradas, mocks que repetem a implementação, callbacks atrasados e exceções engolidas. Remova a mutação e confirme o estado do original.
- Confiança — rastreie validação de caminhos, ocultação de dados sensíveis e privilégios. Use casos sintéticos locais para conferir rejeição e ausência de efeitos colaterais.
