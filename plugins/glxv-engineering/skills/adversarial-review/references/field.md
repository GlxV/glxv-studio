# Matriz de falhas e eficácia dos testes


- Estado concorrente — force ordem A lê, B invalida, A publica. Use barreiras com timeout e capture ordem observada. Um lock só no escritor pode deixar leitores com duas versões.
- Durabilidade — simule falha no arquivo temporário entre flush e substituição. O último resultado válido deve sobreviver. Confira caminhos de recuperação, repetição e espaço livre.
- Ciclo de vida — repita abrir, cancelar, reabrir. Compare threads, handles, listeners, referências e uso estabilizado após aquecimento. Pico isolado de RAM não comprova vazamento.
- Teste verde suspeito — em cópia isolada introduza a falha conhecida. Verifique se a asserção falha pela causa certa, incluindo tarefas puladas, mocks que repetem a implementação, callbacks atrasados e exceções engolidas. Remova a mutação e confirme o estado do original.
- Confiança — rastreie validação de caminhos, redaction e privilégios. Use casos sintéticos locais para conferir rejeição e ausência de efeitos colaterais.
