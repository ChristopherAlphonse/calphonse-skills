# Projection starter

Enough code to draw solid boxes in isometric view. World: x and y on the floor, z up. Screen y grows downward.

```js
// azimuth a and elevation e in radians, s = pixels per world unit
const camera = (a, e, s, ox = 0, oy = 0) => {
  const [ca, sa, ce, se] = [Math.cos(a), Math.sin(a), Math.cos(e), Math.sin(e)];
  const to = (x, y, z) => [ox + s * (x * ca - y * sa), oy + s * ((x * sa + y * ca) * se - z * ce)];
  const depth = (x, y) => x * sa + y * ca; // larger = nearer the viewer
  return { to, depth };
};

// Fit: project every extreme point at scale 1, then choose s and the origin.
function fit(points, w, h, pad, a, e) {
  const c = camera(a, e, 1), q = points.map((p) => c.to(...p));
  const xs = q.map((p) => p[0]), ys = q.map((p) => p[1]);
  const s = Math.min((w - 2 * pad) / (Math.max(...xs) - Math.min(...xs)), (h - 2 * pad) / (Math.max(...ys) - Math.min(...ys)));
  return camera(a, e, s, w / 2 - s * (Math.max(...xs) + Math.min(...xs)) / 2, h / 2 - s * (Math.max(...ys) + Math.min(...ys)) / 2);
}

// An axis-aligned box. For azimuth between 0 and 90 degrees the visible faces are top, +x and +y.
const box = (c, x, y, z, w, d, h) => {
  const P = (...p) => c.to(...p), poly = (pts) => pts.map((p) => p.join(",")).join(" ");
  return {
    top:  poly([P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)]),
    xFace: poly([P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)]),
    yFace: poly([P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)]),
  };
};
```

Paint each box as three `<polygon>`s: `xFace` in one tone, `yFace` in a second, `top` lightest, all with a thin outline. Pick the two side tones by which way each face points relative to the light, not by a random shade.

## Order

For two non-overlapping boxes A and B, A is behind B (paint A first) when any holds:

- `A.x + A.w <= B.x`
- `A.y + A.d <= B.y`
- `A.z + A.h <= B.z`

Build the pairwise relation, then topologically sort. Sorting on `depth(x, y)` of the box centre is fine for items on one level without overlap, and wrong for tall thin parts beside wide low ones. Use the pairwise rule when in doubt. A cycle means the pair interlocks: split one part in two.

## Text on a face

Lay text on a top face with an affine transform: map the unit x vector `(1,0,0)` and unit y vector `(0,1,0)` through `to`, subtract the origin, and set `transform="matrix(ax ay bx by tx ty)"` on the `<text>`. Keep the text node alive and change only its `textContent` when the value changes.

## Moving a part

Build it at its rest position. Move it by the screen vector of the world offset: `to(dx, dy, dz)` minus `to(0, 0, 0)`, applied as `translate(...)` on its group. Nest groups so a head inside a beam inside a gantry composes without extra math.
