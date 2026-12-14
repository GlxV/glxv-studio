# Formato e recuperação de um checkpoint


Um bom registro contém objetivo e critério, estado (branch, HEAD, alterações relevantes), decisão e motivo, dependências e permissões, teste com resultado e evidência, falha em aberto, próxima operação e quando parar. O exemplo a seguir cria um manifesto ao lado de uma nota existente.

```powershell
python <skill>/scripts/checkpoint.py save . andamento.json andamento.md src/main.java
python <skill>/scripts/checkpoint.py check . andamento.json
```

O código de saída 2 indica divergência ou erro de entrada. O manifesto só inclui hashes e caminhos relativos. Ele não recupera conteúdo perdido nem comprova que um teste ainda passa sob outra JVM. Ao transferir entre máquinas declare também a versão do ambiente de execução. Em repositório compartilhado use uma pasta privada permitida ou deixe a nota na conversa.
