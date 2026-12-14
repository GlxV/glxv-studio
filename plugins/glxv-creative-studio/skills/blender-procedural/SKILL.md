---
name: blender-procedural
description: "Crie, adapte, renderize ou inspecione cenas 3D no Blender por Python e CLI. Use para modelagem procedural, Geometry Nodes, materiais, câmera, rig, simulação, animação ou entrega de malha GLB/glTF. Para recodificar um vídeo pronto, use ferramentas de vídeo."
---

# Blender procedural

Identifique primeiro o produto que precisa funcionar. Uma renderização pode depender de luzes e composição que o importador de um jogo jamais verá. Para um modelo, defina também unidades, origem, orientação, orçamento de triângulos e recursos do destino quando relevantes.

Use o Blender disponível com `bpy` integrado. Para automação local, prefira um processo em segundo plano, isolado do projeto aberto. Inspecione scripts e origem dos recursos antes de executar. Trabalhe em uma cópia ao editar arquivos existentes. Os exemplos abaixo inicializam uma cena vazia.

- Para gerar uma miniatura, dirigir a câmera, trabalhar luz, material e instâncias ou diagnosticar a renderização, consulte [Cena e renderização](references/cena.md). [moongarden.py](scripts/moongarden.py) é um exemplo parametrizado com prévia, cena editável e GLB.
- Para rig, curvas, restrições e simulação, consulte [Movimento e cache](references/movimento.md) apenas quando necessário.
- Para intercâmbio e verificação em outro processo, consulte [Exportação e reimportação](references/intercambio.md). [check_glb.py](scripts/check_glb.py) testa malhas em um GLB autocontido.

Para “gere um jardim e entregue o GLB”, inspecione uma prévia, refine a cena e reimporte a exportação. Para “descubra por que o personagem desliza”, compare os pontos de apoio avaliados em coordenadas de mundo nos quadros do contato. Evite reconstruir o projeto para responder a uma dúvida pontual.

Entregue o que foi pedido com versão, parâmetros que afetam reprodução, evidências e limites. Diferencie renderização no Blender, reabertura do projeto, reimportação de geometria e teste no aplicativo de destino.
