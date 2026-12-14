# Provas por plataforma e controles negativos


| Pergunta | Execução e evidência | Falso positivo a descartar |
|---|---|---|
| O HUD aparece no host? | Em cliente autorizado conectado, consulte o esquema de mct, confirme mundo, tela, host e versão, capture antes/depois e evento do servidor se aplicável | Outro cliente ou versão, sobreposição desativada |
| O botão salva? | Playwright no projeto de teste ou Computer Use na janela correta. Clique, reabra, confirme estado persistido e layout em escala real | Aviso de sucesso antecipado apesar da rejeição da gravação |
| O instalador funciona? | Rode o pacote final fora do diretório de build com perfil temporário. Compare versão, DLLs, logs e segunda inicialização | Dependência fornecida pela IDE |
| O vídeo está íntegro? | FFprobe, decodificação até o fim do arquivo (EOF), amostras antes e após cada corte, áudio e relógios | Duração plausível e quadro inicial correto com fim truncado |

Use as ferramentas de automação que a sessão expõe e que o usuário autorizou. Não reutilize cookies nem altere mundos pessoais. Guarde localmente a menor evidência útil com dados privados ocultos. Se o defeito depender de tempo, salve o intervalo e a frequência de amostragem.
