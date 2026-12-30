# Moodboard audit

Updated 2026-12-30. Source: Julia's FigJam moodboard (8 images). Compared against `prototypes/flow.html` (v1 art) and `prototypes/visual-refresh.html` (v2 art).

## What the moodboard does

| Quality | In the moodboard |
|---|---|
| **Linework** | Every object has a thin, slightly wobbly dark-brown ink outline, with drawn details inside: record grooves, scribbled notes, botanical sketches. |
| **Fills** | Textured and painterly: grain, colored-pencil shading, soft cel shading. Nothing is a flat single colour. |
| **Viewpoint** | Flat-lays seen from a slight three-quarter angle: you see the side of the mug and the front of the record player. Interiors use gentle perspective. |
| **Surfaces** | Drawn wooden planks in muted honey-brown, with plank lines, grain and light falling across them. Aged paper with stains and soft edges. |
| **Density** | Cozy clutter: scattered daisies and pink flowers, postcards, a paint palette, a candle in a glass, stacked books, pens, headphones. Objects overlap. |
| **Journals** | The journals are decorated: botanical drawings, handwriting in the margins, pressed flowers. |
| **Colour** | Warm and slightly faded, almost sepia in places. Lots of sage and olive green, honey, terracotta, cream, with muted teal accents. |
| **Light** | Golden, directional light with cast shadows and highlights. Fairy lights and candles glow with soft bokeh. |
| **Layout** | Several images are collages: illustrated panels in a grid with cream gutters. *(This echoes the 9×9 board: the finished board could borrow that panel look.)* |
| **Human touch** | Hands holding tea, a person in a sweater with a cat. Warmth comes from people, not just objects. |

## Where v1 missed

1. No outlines; flat vector shapes. This is the main reason it read as clip-art or AI.
2. Flat fills, no texture or shading.
3. Perfectly top-down, perfectly round shapes. Too geometric.
4. Computer-generated wood noise, too orange and too even.
5. Too sparse: few objects, far apart.
6. Blank journal pages.
7. Saturated colour, no faded warmth.
8. Even lighting, no cast shadows.
9. Fonts (Fraunces + Caveat) are the usual AI-design defaults.

## What v2 changes (`prototypes/visual-refresh.html`)

- Ink outlines on every object, with a slight hand-drawn wobble.
- Pencil-grain texture inside every shape, and shading on one side.
- Three-quarter views for the mug, record player, candle, books and plant pot.
- Hand-drawn planks with grain lines, joints and knots, in muted honey-brown.
- More clutter, from the moodboard's own objects: postcards with pressed-flower drawings, a watercolour palette and brush, a candle in a glass, books, pencils, and scattered daisies and pink flowers, some overlapping the journal's edge.
- ~~A pencil botanical sketch in the letter page's margin.~~ Removed: it looked AI-generated. Replaced by a coffee ring and a pressed daisy held by washi tape.
- A warm, faded colour grade, light from the top left, and cast shadows for every object.
- Five font pairings to compare in context.

## Honest limits

- The v2 art is still drawn in code, so it's a closer *placeholder*, not finished illustration. Code can do outlines, texture and layout well, but not painterly gouache.
- The moodboard images look AI-generated themselves (the writing on the journal pages is garbled). Copying them closely could still read as AI.
- **Decision (2026-12-30):** Julia will keep refining the code-drawn version.
- **Earlier recommendation:** for the shipped site, make the desk scene a real hand-made illustration, drawn by Julia (e.g. in Procreate) or commissioned, exported as layers (desk, objects, light) with the journal area left empty for the interface. That's the strongest way to stand apart from AI-looking work, and it makes the case study.
- **Type:** the most personal option is a font made from Julia's own handwriting (e.g. with Calligraphr) for the letter.
