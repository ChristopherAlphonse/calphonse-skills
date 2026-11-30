---
name: isometric-figures
description: >
  Build an animated isometric SVG figure that explains a technical idea as one real physical machine (a gantry, a lock, a rack of drawers, a test rig), with solid shaded parts, correct painter's order, a framed card, a live readout, and motion that autoplays and is driven by the real model. Use for an explainer figure, an animated or isometric diagram, or a "show how X works" illustration for docs, a blog post or a landing page.
---

# Isometric figures

The object is the explanation. Invent one machine whose working is the concept, build it from many small solid parts, and let a real model move it. Labelled boxes and arrows are the failure this skill exists to prevent.

## Steps

1. **Truth first.** Write the concept as a small pure model with real numbers (sizes, counts, thresholds, rules), then ship it as an actual JavaScript `calc(input)` that returns those numbers. The simulation decides what happens; the drawing only plays it back. Never hand-type a result into the art or the readout, and never put the algorithm inside animation callbacks. Assert `calc` against a known input before the figure runs.
2. **Pick the machine.** One sentence: "X moves, which means Y." Test the mapping by asking what each part stands for. A part with no meaning is decoration, remove it.
   - Axes can carry meaning. A lane position can be a key, a distance can be latency.
3. **Parts list before geometry.** Write 40 or more parts, grouped: base (plate, feet, groove, screws), structure (rails, posts, stops), mechanism (carriage, plunger, head), controls (knob, lamp), and the subject itself. Every part sits on another part. Recipes: `references/craft.md`.
4. **Camera and scale.** World units are about 1 px, x and y on the floor, z up. Default azimuth 30 to 45 degrees, elevation 30. Fit the projection to every extreme point so the figure fills 55 to 65 percent of its card. Code: `references/projection.md`.
5. **Draw static art once.** Build every static path at startup. Moving parts are built at a rest position and moved with a group transform. Rebuild only parts whose shape changes.
6. **Paint back to front, bottom to top.** Parts that move are drawn in the slot where they physically sit. If a part can pass both in front of and behind something, split it into a back half and a front half. Rules: `references/craft.md`.
7. **Frame it.** A card with the figure number at top left, a short title at top right, the interaction hint at bottom left and a live readout at bottom right. Legend keys and a one-paragraph caption sit below the card. Let the card scale with the viewport instead of sitting at a fixed narrow width: a cap around 1400 px makes the figure readable on an ultrawide screen without making it taller than a laptop viewport. The caption uses the full card width, not a `ch`-limited column.
8. **Make it live.** See Motion below.
9. **Verify, then ship.** See Completion.

## Look

- Solid, not wireframe. Every part is filled and painted in order; nothing shows through.
- One tone per visible side face (two at azimuth 30 to 60 degrees, up to four on a rotated camera), a lighter top, a bevel on the top edge, a soft shadow under the base and under anything lifted.
- Monochrome. Tone encodes role: base darkest, structure mid, subject lightest.
- The one bright accent is the part that carries the concept's state: the lock, the carried block, the active slot. Pick it by asking what the viewer should watch, never for contrast alone.
- Colour only for state: green for success, match or open; red for failure, mismatch, eviction or blocked. A lock held or refused counts as state. Use a CSS state attribute on the part (`data-s="ok"`), never a rebuilt path.
- Make the state readable without the readout: a viewer should see who holds the lock, which slot matched, which gate is closed, from colour and position alone.
- Thin lines (about 0.6 px), screws as tiny dots, ruler ticks every 4 to 5 units with a longer one every fifth, knurling on knobs, a label plate.
- Detail floor: at least 40 parts, and every large face carries something real (a seam, a ruler strip, a plate, a row of screws, an end stop). A plain slab wider than a third of the figure is unfinished.
- Words stay out of the drawing except short text that is the data itself (a block number, a tag) and at most a few tiny engraved zone names.

## Rules that get figures rejected

- **Abstract stacks.** Floating slabs that mean "layers" read as nothing. Use drawers, trays, cards in a holder.
- **One big plain slab.** Split it: base, carriage, parts, groove, screws.
- **Blueprint furniture.** No leader lines, balloons, dimension arrows or dashed hidden edges in the drawing.
- **Lines that end in mid air.** Every line ends on a face, another line, an outline or a terminal dot. Only a needle tail or a printed-text rule may stop on a bare face.
- **A texture that stops dead.** Ribs, seams, grooves and rule lines end on a real edge or fade out.
- **Parts that pass through each other.** A moving part never intersects a static one in any frame. Keep clearance, or make the contact flush.
- **Fixing order by eye.** Nudging a depth key until one screenshot looks right breaks another pose. Reason from separating planes (see craft).
- **Numbers with no calculation.** An index, count or result typed into the markup instead of returned by a JS `calc` and read back by the renderer.
- **A card stuck at phone width.** A narrow fixed max-width that forces zoom on a wide monitor, or a caption narrowed to a `ch` column while the card is wide.

## Motion

- **It moves without being touched.** An idle loop starts on load. Waiting for Play makes a figure look static. Reduced motion shows one still frame and offers Step.
- Constant speed for travel, so distance stands for time. A longer path takes proportionally longer.
- Put ease in the model (an acceleration cap and braking near the goal), not in the renderer, so the numbers and the picture cannot disagree.
- Ease starts and stops. No bounce, no elastic overshoot.
- Pause when offscreen. "Finish the current action" means: let every move already in flight arrive, freeze the model's timers, then stop once every part is at rest. Never freeze mid-move.
- Reduced motion: run the model forward a few seconds so the still frame shows something happening (contention, a hit, a miss), start paused, and let Step advance it.
- A failed invariant stops the loop visibly (the readout says so). Never throw inside the animation frame and freeze silently.
- Controls only where they add value: Play/Pause, Step, Restart, speed.
- Every number on screen comes from the same model that moves the parts.
- Use nested group transforms: gantry, then head, then pin, each translating its children, so axes compose.
- Output a theme-aware page: an explicit theme attribute wins, then the system preference, in one file.
- The card's corner text (figure number, title, readout) lives in HTML rows around the SVG, not inside it, so it stays readable on a phone. At 390 px the figure fills the card width.

## Completion

Done when all of these hold:

- The model is a runnable JS `calc` and is correct, with a one-line self-check (an assertion on a known sequence).
- The idle loop runs, resets cleanly and can be replayed.
- A screenshot at three moments of motion shows the parts in different places, in both light and dark themes.
- No part is hidden wrongly, no line floats (run `references/line-check.js` and read what it lists), the console is clean.
- At 4x zoom no region is bare: each area has a real part (a screw, a seam, a tick, a plate).
- The page works at 390 px wide, scales up on a wide viewport without horizontal overflow, and keeps a visible keyboard focus.

## Good and bad

- Good: a head on a beam probes numbered slots; a miss sends it down a long rail to a far bay and back. Distance is latency, lanes are keys.
- Bad: three labelled rectangles joined by arrows with the word "cache" on one.
- Good: state shown by a slot turning green or red, driven by `data-s`.
- Bad: colour used on every part "for clarity".

## References

- `references/craft.md`: parts recipes, tones, painter's order, text on faces, themes, state styling, checks.
- `references/projection.md`: a minimal projection, box solid and depth-order code to start from.
- `references/line-check.js`: a floating-line check to run in the page.
