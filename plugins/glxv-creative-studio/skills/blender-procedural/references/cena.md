# Scene setup and rendering

## Run the miniature scene in Windows PowerShell

Start in the skill directory with a verified installation of Blender 4.5 LTS. Adjust `$bl` for your environment. Relative output paths resolve from the working directory. Choose new directories outside the skill installation.

```powershell
$bl = (Get-Command blender -CommandType Application -ErrorAction Stop).Source
& $bl --version
$flags = @('-b','--factory-startup','--disable-autoexec','--offline-mode','--python-exit-code','2')
$scene = (Resolve-Path '.\scripts\moongarden.py').Path
$test = Join-Path $env:TEMP ('moon-' + [guid]::NewGuid())
& $bl @flags --python $scene -- --out "$test\preview" --width 720 --samples 6 --preview
if ($LASTEXITCODE) { throw 'Preview render failed' }
```

After checking the framing and lighting, use the same seed for both passes.

```powershell
& $bl @flags --python $scene -- --out "$test\master" --width 2160 --samples 64 --seed 218
if ($LASTEXITCODE) { throw 'Check the first Blender error' }
```

`--` separates the script arguments from Blender options. Set `--python-exit-code` before `--python` so the calling process receives an error on exception. `--disable-autoexec` restricts automatic execution in the file you open. Code you explicitly supply still runs. Failures after export may leave a partial deliverable. Check all three files and rerun in a new directory if necessary.

## Build for revision

- Set the scale and camera framing before subdividing. For orthographic projection, adjust `ortho_scale` and the viewing direction. For perspective, move the camera closer or farther away to change the relationship between depth planes, then adjust the lens to reframe. Look for unintended tangencies at reduced resolution.
- For repeated solids, batch positions and indices with `mesh.from_pydata` and use one object per editable group. For interactive repetition, use Geometry Nodes. Expose density, scale and seed with `node_group.interface.new_socket`. Connect points to `Instance on Points`, vary rotation and scale by stable ID and realize instances only when the receiving application needs explicit geometry. Check that conversion preserves the attribute domain.
- When sweeping a profile along a curve, transport the previous axis by projecting it onto the plane perpendicular to the new tangent. Handle zero-length segments and reversals before computing the cross product. Inspect normals, duplicate vertices and the seam on closed curves. In the example, `Part` separates groups and `tube` handles regular segments.
- Convert palette RGB values from sRGB to linear before assigning them to color sockets. Use non-color data for masks, normals and roughness. Combine a broad source that reveals volume with a rim light. Check highlights and dark materials under the same color management settings. A small emitter may need a local light to illuminate its surroundings.
- If the preview is dark, check the active camera, visibility, light scale and exposure before raising the sample count. For noisy reflections, test light source area, roughness and denoising on a crop. Compare results with compositing on and off. To measure performance, time geometry preparation, rendering, denoising and writing separately. Record the version and device used.

The example uses Cycles on the CPU, a composited glow and an orthographic camera. Changing `--seed` varies the distribution of flowers, stones and particles. To explore a different art direction, adapt a copy of the construction functions, materials and camera.
