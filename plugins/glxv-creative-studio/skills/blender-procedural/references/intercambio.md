# Exportação e reimportação

## Contrato de saída

Use GLB autocontido para entrega em arquivo único ou glTF separado para inspecionar JSON e atualizar texturas individualmente. No Blender, confira os parâmetros disponíveis no executável com `bpy.ops.export_scene.gltf.get_rna_type().properties.keys()`. Evite replicar opções entre versões sem essa checagem.

Selecione explicitamente as partes do modelo. Inclua o esqueleto (armature), os objetos ancestrais e animações necessárias. O exportador costuma cuidar da conversão de eixos. Teste uma referência assimétrica antes de girar a cena manualmente. Compare dimensões em coordenadas de mundo e pivô. Confirme o modo de interpolação, a unidade de tempo e a pose inicial no destino.

Prefira saídas reconhecidas do Principled BSDF. Converta redes específicas do renderizador em texturas UV quando a aparência precisar sobreviver. Em mapas de dados, confira espaço de cor, canais de oclusão/rugosidade/metal e orientação da normal tangente. Inspecione costuras UV, transparência e faces vistas por trás. Composição, HDRI e luzes de área podem não acompanhar a exportação.

## Verificação em processo vazio

Na pasta da skill, usando as variáveis do [exemplo de render](cena.md), execute

```powershell
& $bl @flags --python .\scripts\check_glb.py -- "$test\master\Tsukimi.glb" --min-meshes 14 --min-materials 27
if ($LASTEXITCODE) { throw 'GLB não passou na reimportação' }
```

O verificador destina-se a GLB 2.0 local confiável com um único buffer BIN, sem URI externa ou data URI. Ele confere comprimentos, intervalos de buffer, reimportação, coordenadas finitas e limites mínimos solicitados. Relata extensões, quantidade de objetos de malha, materiais, triângulos e dimensões. Ajuste os mínimos para outra cena. Uma saída `GLB_OK` não certifica o padrão inteiro nem testa o visualizador final.

Se a geometria sumir, verifique seleção, instâncias, modificadores e visibilidade. Se a malha aparecer preta, teste com iluminação neutra, confira normais e suporte a extensões. Se houver excesso de triângulos, meça a malha avaliada e ajuste primeiro a seção de tubos, tesselação de perfis, bevel e objetos pequenos repetidos. Compare a silhueta no tamanho real.

Referências técnicas em [glTF 2.0 da Khronos](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) e no [exportador glTF do Blender](https://github.com/KhronosGroup/glTF-Blender-IO).
