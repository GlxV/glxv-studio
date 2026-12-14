# Motion, deformation and simulation

## Diagnose sliding contact

Define the interval during which the paw or sole should stay planted. Evaluate the same anatomical landmark in world space, accounting for constraints, parent transforms and motion of the armature object. This example samples a bone whose tip marks the contact point.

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

Exhaust the generator or close it. If the surface moves, transform the point by the inverse of the support object's matrix at each frame. Compare tangential displacement and separation along the normal. If the foot pivots on the toe, measure the toe during that phase. To assess weights and deformers, sample evaluated vertices with stable topology and release each `to_mesh()` result with `to_mesh_clear()`.

## Create the motion

Set bone axes and roll in the rest pose before assigning weights. Separate controls from deform bones. For a leg, test near-full extension, deep flexion and weight transfer. A pole target outside the intended plane can flip the knee. Inspect normalized weights at the shoulders, hips and other bends during the action.

For scripted animation, set FPS and `fps_base`, use `frame_set` and key the relevant channels with `keyframe_insert`. Maintain sign continuity between quaternions. Curves with automatic tangents can overshoot a mechanical limit. For a loop, compare position and velocity at the seam and avoid encoding the same instant twice.

## Simulate while preserving state

Isolate each bake by scene version, seed and frame range. Tune scale, colliders, thickness and steps per frame on a short segment that includes the fastest collision. Tunneling may require more substeps or a thicker collider. Start evaluation at the beginning of the cache, allow time for settling and respect dependencies between frames. Parallelize only independent or already baked segments.

Reopen a copy and render the first, a middle and the last frame. Check contacts, sudden jumps and external files. For export, bake constraints and IK into evaluated keyframes as needed. A simulation with changing topology may require Alembic or a rendered sequence. Agree on a format with the recipient before assuming glTF compatibility.
