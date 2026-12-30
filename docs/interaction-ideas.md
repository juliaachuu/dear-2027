# Desk interaction ideas

Updated 2026-12-30. Small, optional details for the objects around the journal. Nothing here may block or distract from the journal itself.

## What other portfolios do

| Site | Detail worth borrowing |
|---|---|
| [Josh Comeau](https://www.joshwcomeau.com/blog/whimsical-animations) | Small sounds on buttons, several recordings per sound so it never repeats exactly; a "Like" that rises in pitch. ([use-sound](https://www.joshwcomeau.com/react/announcing-use-sound-react-hook/)) |
| [Henry Heffernan](https://github.com/henryjeff/portfolio-website) | 3D desk with a working retro computer: per-key sounds, ambient office sound, a radio, an always-visible mute. No audio until you click in. |
| [c-na.dev](https://discourse.threejs.org/t/my-portfolio-is-a-retro-workshop-desk-you-can-actually-use/95359) | Retro workshop desk: a floppy flies into the Mac to open a project, a real lamp switch, flipping notebook pages, an idle screensaver, a hover state on every object. |
| [andriibabintsev.com](https://github.com/snokke/my-interactive-workspace) | 14 working objects (window, chair, keyboard that mirrors your real keys) plus a "highlight active objects" hint. |
| [ultragrid.studio](https://tympanus.net/codrops/?p=123114) | Every desk object is navigation: "information architecture, disguised as furniture." |
| [Bruno Simon, My Room in 3D](https://my-room-in-3d.vercel.app) | Small controls change room details (speaker light colour, bouncing logo). |
| [Lynn Fisher, 2021](https://lynnandtonic.com/thoughts/entries/case-study-2021-refresh/) | Rooms change as you resize; hidden extras live in the widest scene; a text description for screen readers. |
| [ayushkumar.tech](https://discourse.threejs.org/t/night-workspace-an-interactive-3d-room-portfolio-built-with-three-js/96127) | Project books open into two-page spreads; the author asks whether clickability is clear enough. |

**Patterns:** objects behave like the real thing; every interactive object reacts on hover; the best details tie back to the main content; sound is tactile, varied and always mutable; objects do something on their own when left idle; secrets reward a closer look.

**Cautions:** the site works fully without sound, and sound is off until the visitor chooses it; novelty wears off fast, so keep repeated interactions quiet; keep motion short (under ~300ms), interruptible, and respect reduced motion ([Emil Kowalski](https://emilkowal.ski/ui/great-animations), [Rauno Freiberg](https://rauno.me/craft/interaction-design)); make clickability obvious; never block the journal.

## Ideas for this desk

**Objects that do the real thing**
1. **Record player = the sound switch.** Click: the tonearm swings onto the record, the vinyl spins, soft lo-fi plays. Click again to lift it. It's the only way sound turns on, so the "mute button" is an object, and sound is off by default.
2. **Candle = the light switch.** Click to blow it out (the flame gutters, a curl of smoke, the desk dims slightly); click to relight. Later, this could switch to the "rainy night" dark mode.
3. **Mug, a sip at a time.** Hover: the steam leans toward the cursor. Each click takes a sip and the coffee level drops; once it's empty, a click refills it. (Ties to the coffee ring on the page.)
4. **Fairy lights.** Hovering a bulb brightens it; clicking the string cycles twinkle, steady and off.

**Objects that tie into the goal flow**
5. **The plant grows with you.** Each finished square adds a new leaf. It sits beside the pressed flowers as a second, quieter reward.
6. **Paint palette picks your ink.** Clicking a paint pan sets the colour of the final stamp (and maybe the pressed flowers).
7. **The envelope sends your board** (wide screens): at the end it opens to save or share the poster.
8. **The books are the guide.** Clicking the stack opens "How this works".

**Small secrets**
9. **Polaroid flips over** to show a handwritten note on the back (a good place for "made by Julia").
10. **Glasses as a magnifier:** drag them over the journal to see a lens zoom.
11. **Daisies can be picked up** and dropped onto the page, where they press flat.
12. **Pencils roll** a little when hovered.

**Rules for all of them:** hover reaction on everything clickable; under 300ms; disabled during page turns; reduced motion swaps them for simple fades; no sound until the record player is switched on.
