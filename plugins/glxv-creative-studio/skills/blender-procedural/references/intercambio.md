# Export and reimport

## Output requirements

Use a self-contained GLB for single-file delivery or separate glTF files to inspect JSON and update individual textures. In Blender, check the options available in the installed executable with `bpy.ops.export_scene.gltf.get_rna_type().properties.keys()`. Check before copying options across versions.

Select the model parts explicitly. Include the armature, ancestors and required animations. The exporter usually handles axis conversion. Test an asymmetric reference before manually rotating the scene. Compare world-space dimensions and the pivot. Confirm interpolation mode, time unit and initial pose in the target application.

Prefer Principled BSDF outputs the exporter recognizes. Bake renderer-specific networks into UV textures when you need to preserve appearance. For data maps, check color space, occlusion/roughness/metallic channels and tangent-space normal orientation. Inspect UV seams, transparency and back faces. Compositing, HDRI environments and area lights may not carry over.

## Verify in a clean process

From the skill directory, use the variables from the [rendering example](cena.md) and run the following command.

```powershell
& $bl @flags --python .\scripts\check_glb.py -- "$test\master\Tsukimi.glb" --min-meshes 14 --min-materials 27
if ($LASTEXITCODE) { throw 'GLB reimport failed' }
```

The checker is intended for trusted local GLB 2.0 files with a single BIN buffer and no external or data URIs. It checks lengths, buffer ranges, reimport, finite coordinates and the requested minimums. It reports extensions, mesh object count, materials, triangles and dimensions. Adjust the minimums for other scenes. A `GLB_OK` result neither certifies full compliance with the standard nor tests the final viewer.

If geometry disappears, check selection, instances, modifiers and visibility. If the mesh appears black, test under neutral lighting and check normals and extension support. For excessive triangle counts, measure the evaluated mesh and start by adjusting tube cross sections, profile tessellation, bevels and small repeated objects. Compare the silhouette at actual size.

See the [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) and the [Blender glTF exporter](https://github.com/KhronosGroup/glTF-Blender-IO).
