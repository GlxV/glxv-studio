# Diagnóstico de fronteiras nativas


- Loader — confira caminho e versão do módulo realmente mapeado, dependências transitivas e bitness com dumpbin /headers e /dependents quando disponíveis. Valide assinatura e procedência. Evite alterar PATH global ou baixar DLLs avulsas.
- ABI — confira layout, alinhamento, convenção de chamada, UTF-16, unidade em bytes ou caracteres e dono do alocador. Não atravesse a FFI com panic ou exceção. Em Rust use representação C adequada e mantenha vivos buffers usados assincronamente.
- Crash — em dump autorizado, compare código, pilha e módulo da exceção, com PDB da mesma build. No WinDbg, !analyze -v, .ecxr e k ajudam a localizar o contexto. O último frame pode ser a vítima de corrupção anterior. Reproduza sob diagnóstico de memória na build descartável.
- UI e Tauri — cheque thread de janela, dispatch para o loop, WebView2, ACL de comandos do app e cancelamento do worker no fechamento. Exercite abrir, cancelar, reabrir e sair. Conte handles e threads depois do estado ocioso.
- Distribuição — teste usuário sem privilégios extras, espaços e acentos no caminho, runtime C++, DPI misto e desinstalação em perfil descartável.

## Experimento de falha ao sair

A execução pela IDE pode carregar outra DLL. Confira módulo real e estado dos símbolos no WinDbg com `lmvm module` antes de interpretar a pilha. Se o minidump omitir o heap, registre a lacuna. Não publique o dump bruto.

Se um callback disputar o encerramento, registre inscrição, cancelamento, último callback, conclusão da thread e liberação em relógio monotônico. Feche com trabalho pendente e compare com o fechamento em repouso. Evento após a liberação sugere erro de ciclo de vida. Aguarde o fim do trabalho antes de liberar seu contexto, evitando bloquear a thread da interface à espera de um callback que precisa dela. Repita as duas ordens com prazo limitado.

[WinDbg](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/analyzing-a-user-mode-dump-file) · [GetLastError](https://learn.microsoft.com/en-us/windows/win32/debug/retrieving-the-last-error-code) · [Rust FFI](https://doc.rust-lang.org/nomicon/ffi.html)
