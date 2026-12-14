---
name: windows-native-engineering
description: "Diagnostique crashes, ABI, DLLs, concorrência e empacotamento em Win32, C++, Rust ou Tauri no Windows."
---

# Windows nativo

Fixe build, arquitetura real do processo, versão do Windows, módulos e símbolos correspondentes. Separe falha de resolução da DLL, contrato ABI e defeito de execução. Capture GetLastError imediatamente após a chamada que sinalizou falha quando a API o definir. Preserve o HRESULT ou NTSTATUS original.

Reduza a falha a um programa próprio ou cópia de teste. Trace propriedade e duração de cada ponteiro, handle e callback até a liberação, inclusive cancelamento e encerramento. Verifique o pacote instalado fora do ambiente do compilador. Dumps podem conter dados privados, guarde localmente só o necessário.

[Diagnóstico de fronteiras nativas](references/field.md)

**Exemplo** — Investigue o crash na saída da versão empacotada de um aplicativo Tauri com DLL própria.
