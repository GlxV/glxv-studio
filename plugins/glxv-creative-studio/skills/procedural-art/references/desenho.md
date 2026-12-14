# Visual construction

## Choose control points

Start with a thumbnail in two or three tonal values. Picture the piece as a dark mass on paper. If a silhouette needs internal detail to be recognizable, try changing the gesture, framing or space between shapes. Decide where contrast should peak and where the eye can rest.

For a human figure, mark the support points, line of action and tilt of the shoulders and pelvis. Build the rib cage and pelvis as oriented volumes. Relate hands, elbows, knees and ankles through segment lengths in three-dimensional space. Use the character's own head as a unit of measurement. Foreshortening reduces the projected length while the anatomical segment retains its length. Wrap the contour around the masses and check overlaps at the armpit, neck and support points. In a static pose, check where the center of mass projects onto the base of support.

For a heron in profile, locate the beak, eye, curve of the neck, chest mass, wing fold and supporting foot. Vary neck thickness along the curve. Group feathers into planes that follow the wing. Test the silhouette before adding feather barbs and highlights. If there is a setting, use a common horizon and consistent vanishing points and project the shadow from the foot.

## From centerline to surface

In `koi.py`, `Carp.frame` samples a Bézier curve by distance and returns the center, tangent and radius. Express the contour as `P(s) ± r(s) N(s)`. For internal markings, offset by a fraction of the radius along the normal. If the radius exceeds the local radius of curvature, the contour may intersect itself. Reshape the curve or narrow the cross section. Position eyes and joints in the same local coordinate system so they follow changes in gesture.

Keep handles collinear at smooth joins. Break tangent continuity where the drawing calls for a fold. A pressure-sensitive stroke can consist of two contours with variable spacing joined at their ends. For hatching, vary spacing with light and align strokes with the cross section of the volume. Varying thickness and density often conveys more than adding random noise at every vertex.

## Color and finishing

Separate form shadows, cast shadows and reflections. Check readability in grayscale before increasing saturation. Sharpen the focal area and soften edges and contrast in distant planes. Confine texture to the corresponding material and keep the seed fixed across frames. At small sizes, look for hairlines, moiré, alpha fringes and tangencies at the border.

For a vector editor, group parts by function, keep the sketch on a layer you can hide and check IDs, gradients and clipping paths after reopening. For raster work, render at or above output size and inspect the downscaled result. The [SVG 2 standard](https://www.w3.org/TR/SVG2/paths.html) describes path commands and curve handling.
