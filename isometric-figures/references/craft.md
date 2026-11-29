# Craft

## Parts vocabulary

Build recipes from solids and thin lines. Each sits on another part.

- **Base plate on feet.** A shaded plate with a soft shadow, four round feet (flange plus foot), a groove inset 4 to 5 units from the edge, a ring and dot at each corner for screws, and a ruler strip with ticks.
- **Rail.** A low bar with end stops and a dot at each end. Ticks on its top edge every 10 units.
- **Carriage or gantry.** Two foot blocks on rails, uprights, a cross beam with a ruler on top, a head that wraps the beam as a saddle. Header text on the head top shows the live value.
- **Knob.** A short cylinder with vertical knurl lines and one bright pointer line on top.
- **Lamp.** A small cylinder whose top and sides switch to green through a state attribute.
- **Bin or slot.** A raised pad on a recessed frame. Its top shows what it holds. Text on it is a separate live node.
- **Dial.** A disc with radial ticks and a needle rebuilt per frame.
- **Spring.** Draw as two halves, a back half before the rod and a front half after.
- **Label plate.** A thin slab with up to three rule lines. The only place for a tiny engraved zone name.

## Tones

- Base and feet darkest, structure mid, the subject lightest.
- Grooves faintest, minor ticks low, major ticks mid, the zero mark high.
- One accent part is the brightest thing in the figure.
- Colour is for state only (green match, red mismatch or eviction), set by a CSS attribute on the part.

## Painter's order

- Static items first, in back-to-front order using the pairwise rule in `projection.md`.
- Moving items last, if every static item they can overlap is lower than the moving part's underside. Check by comparing screen height: a part nearer the viewer than a raised beam never overlaps the beam when the beam's underside is higher than the part's top.
- A moving part that passes both in front of and behind something is two draws: a back half before it, a front half after.
- Worked example, a carriage passing a gate: while the carriage's front edge is left of the gate, draw the carriage before the gate bar. Once it has crossed, draw it after. Switch the DOM order only when the carriage's x crosses the gate's x.
- Parts that hang from a mover (a rod, a carried block) are drawn inside its group, in the order they occupy space: rod, carried block, then the head that holds them.

## State styling

Give each stateful part a wrapper group with a `data-s` attribute. Style descendants (`.bin[data-s="ok"] .top`) so the fill and edge change without rebuilding paths. Use `color-mix` of the theme's green or red into the part's own top colour so it stays legible in both themes.

## Themes

Define every colour as a token on the figure wrapper. Dark and light each get their own values. Set the theme from the host: an explicit theme attribute wins, otherwise the system preference, and watch both for changes. Shadows lighten in dark and darken in light.

## Text on faces

Fit the text to its face at its widest value. Keep it large enough to read at 1x. Block numbers and tags are data and belong on the part; everything else goes in the card corners, legend or caption.

## Checks before shipping

- Capture at three moments of the loop in both themes. Positions must differ and nothing may overlap wrongly.
- Run `references/line-check.js` in the page. It lists lines whose two ends both touch nothing. Fix each, or mark a line that stands for printed text with `data-free`.
- A tick may have one free end if the other end sits on its ruler strip.
- Zoom to 4x over the subject. Add real parts wherever a region is bare.
- Run the model alone on a known input and assert the result.
- Confirm the page works at 390 px and with reduced motion.
