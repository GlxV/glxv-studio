# Movimento, deformação e simulação

## Diagnosticar um contato que escorrega

Defina o intervalo em que a pata ou sola deveria permanecer fixa. Avalie o mesmo marco anatômico em coordenadas de mundo, incluindo restrições, transformações dos objetos pai e movimento do objeto de armação (armature). Um exemplo de leitura para um osso cuja extremidade marca o contato é

```python
def sample_contact(scene, rig, bone, frames):
    original = scene.frame_current, scene.frame_subframe
    try:
        for frame in frames:
            scene.frame_set(frame)
            evaluated = rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
            p = evaluated.matrix_world @ evaluated.pose.bones[bone].tail
            yield frame, tuple(p)
    finally:
        scene.frame_set(original[0], subframe=original[1])
```

Consuma o gerador até o fim ou feche-o. Se a superfície se move, transforme o ponto pela inversa da matriz do apoio em cada quadro. Compare deslocamento tangencial e separação normal. Se o pé gira sobre a ponta, meça a ponta durante essa fase. Para pesos e deformadores, amostre vértices avaliados com topologia estável e libere qualquer `to_mesh()` com `to_mesh_clear()`.

## Criar o movimento

Oriente os eixos e a rotação longitudinal (roll) em pose de repouso antes de distribuir pesos. Separe controles e ossos deformadores. Para uma perna, teste extensão quase total, flexão profunda e troca de apoio. Um alvo de polo fora do plano pretendido pode inverter o joelho. Inspecione pesos normalizados em ombros, quadris e outras dobras durante a ação.

Para animar por script, defina FPS e `fps_base`, use `frame_set` e grave os canais relevantes com `keyframe_insert`. Mantenha continuidade de sinal entre quatérnios. Curvas com tangentes automáticas podem ultrapassar um limite mecânico. Em um ciclo, compare posição e velocidade na emenda e evite codificar duas vezes o mesmo instante.

## Simular sem perder o estado

Isole cada bake por versão da cena, seed e faixa. Ajuste escala, colisores, espessura e passos por quadro com um trecho curto que inclua a colisão mais rápida. Atravessamento pode exigir mais subpassos ou um colisor mais espesso. Comece a avaliação no início do cache, inclua margem de estabilização e respeite dependências entre quadros. Só paralelize trechos independentes ou já congelados.

Reabra uma cópia e renderize o primeiro, um intermediário e o último quadro. Verifique contatos, saltos e arquivos externos. Para exportar, transforme restrições e IK em chaves avaliadas quando necessário. Uma simulação com topologia variável pode exigir Alembic ou sequência renderizada. Combine o formato com o destino antes de assumir compatibilidade em glTF.
