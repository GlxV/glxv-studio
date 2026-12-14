# Isolamento de crashes de ciclo de vida


1. Em pasta autorizada, compare hashes e consulte fsutil hardlink list para o arquivo candidato quando disponível. Não edite no lugar um arquivo compartilhado com o gerenciador. Guarde lista de mods, prioridade e versões.
2. Em UE4SS, consulte a [API da versão](https://docs.ue4ss.com/). Valide caminho, classe e função refletida em runtime. Referências a UObject podem expirar em viagem, respawn ou coleta. Reobtenha o alvo no evento certo, valide no momento da chamada e execute operações de jogo na thread apropriada.
3. Em Lua, instrumente apenas o evento suspeito. Inclua identidade da instância e contagem de callbacks, limpe timers e hooks na recarga. Um pcall não garante recuperação de exceção nativa.
4. Para Blueprint e conteúdo cozido, confronte versão, ponto de montagem, dependências, prioridade e uso de Pak ou IoStore. Preserve o original. Não contorne proteções.
5. Teste save novo descartável e cópia compatível, reinício frio, recarga e retorno ao menu. Não sincronize o teste com a nuvem. Se só uma combinação falha, reporte o menor conjunto confirmado.
