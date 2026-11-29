# Isometric Figures Skill

Build one animated drawing that explains a technical idea as a working machine. A head probes numbered slots, a carriage travels down a rail, or a lock holds a key. The machine carries the explanation. Labeled boxes joined by arrows are what this skill exists to prevent.

The motion comes from a small model with real numbers. The drawing plays back what the model does, so the picture and the numbers cannot disagree.

## How to Use

In your agent chat, say something like:

```
make an isometric figure of how a hash map finds a key
```

```
explain cache eviction as an animated machine for a blog post
```

```
draw a lock that can hold or refuse a key, with a live readout and a step button
```

## What Happens

1. **Model first.** The idea becomes a set of rules with real numbers: sizes, counts, thresholds. The rules decide what happens and the drawing shows it.
2. **Pick the machine.** One sentence says what moves and what that means. A lane can be a key, a distance can be latency. Parts with no meaning are cut.
3. **List the parts.** Write at least 40 solid parts before drawing any of them: a base, a frame, moving parts, controls and the subject. Each part sits on another part.
4. **Set the camera.** Put x and y on the floor and z up, at a fixed angle. Fit the projection so the figure fills 55 to 65 percent of its card.
5. **Draw once, paint in order.** Static parts are built at startup. Moving parts are built at rest and shifted with transforms. Everything is painted back to front, bottom to top, so nothing shows through.
6. **Frame it.** A card holds the figure number, a short title, an interaction hint and a live readout. A legend and a short caption sit below the card.
7. **Make it move.** An idle loop starts on load. Travel speed stays constant, so a longer path takes proportionally longer. Ease lives in the model, not the drawing, and there is no bounce.
8. **Check it.** The model passes a one-line self-check, the loop resets cleanly, screenshots at three moments differ, and the page works at 390 px wide.

## Output

One page with an SVG figure and its card. It follows the system light or dark setting unless a theme is set on the page. Corner text is HTML, so it stays readable on a phone. Color marks state only: green for a match or a pass, red for a miss or a block. Every number on screen comes from the model. Reduced motion shows one still frame and offers a Step button.

## Rules

- The drawing is solid, not wireframe. One tone per visible side, a lighter top, and a shadow under the base. The base is darkest and the subject is lightest.
- One bright accent marks the part that carries the state. Everything else stays monochrome.
- Every large face has something real on it: a seam, a row of screws, a ruler strip, a label plate. A bare slab wider than a third of the figure is unfinished.
- No floating slabs labeled "layers", no leader lines, no dashed hidden edges, no lines that stop in mid air.
- A moving part never passes through a static one. Give it clearance or make the contact flush.
- Words stay out of the drawing, apart from short text that is the data itself, such as a block number.

## Layout

| Path                       | Purpose                                                             |
| -------------------------- | ------------------------------------------------------------------- |
| `SKILL.md`                 | The rules and steps the agent follows                               |
| `references/craft.md`      | Parts recipes, tones, paint order, text on faces, state styling, checks |
| `references/projection.md` | A minimal projection, box solid and depth-order code to start from  |
| `references/line-check.js` | A check for floating lines to run in the page                       |
