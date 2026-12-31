# PRD — Harada goal board (working name TBD)

Status: draft v0.16 · Live: https://dear-2027-journal.vercel.app · Owner: Julia Chu · Updated 2026-12-30 · Target: mid-January 2027

> **[Decided]** = Julia has agreed. **[Proposed]** = Claude's suggestion, open for discussion. Open questions are collected in §16.

---

## 1. Summary

A small website that walks people through setting New Year's goals with the Harada Method, one gentle question at a time. You start with one broad goal for the year, break it into up to eight sub-goals, then list the small things you'd do for each. At the end you have a finished goal board to print or set as your phone wallpaper.

It's a side project with two jobs:
1. **For users:** make goal setting feel calm and doable instead of overwhelming.
2. **For Julia:** a portfolio piece that shows visual and interaction taste, built end to end with Claude.

## 2. Background

### The method
The Harada Method was created by Takashi Harada, a Japanese track coach. Its best-known tool is the **Open Window 64** chart (also called a Mandalart). Shohei Ohtani made one in high school, and it's the most famous example.

```
┌─────────┬─────────┬─────────┐
│ actions │ actions │ actions │   The centre holds one broad GOAL,
│  for S1 │  for S2 │  for S3 │   surrounded by up to 8 SUB-GOALS (S1–S8).
├─────────┼─────────┼─────────┤
│ actions │ S1 S2 S3│ actions │   Each sub-goal becomes the centre of
│  for S8 │ S8 GOAL │  for S4 │   an outer block, where it gets up to
│         │ S7 S6 S5│         │   8 ACTIONS of its own.
├─────────┼─────────┼─────────┤
│ actions │ actions │ actions │   1 goal + 8 sub-goals + 64 actions = 81 cells
│  for S7 │  for S6 │  for S5 │
└─────────┴─────────┴─────────┘
```

Each level gets more concrete: **goal** = a direction for the year, **sub-goal** = an area that supports it, **action** = something you can do this week. The full method also has a long-term goal sheet, a daily routine checklist and a diary. These are out of scope for v1.

### Inspiration [Decided]
- **[Untangle](https://untangle-thoughts.vercel.app/)** is the model for the *flow only*, not the look. It asks one question at a time, as a quoted serif question with a short helper line. It offers chips to pick from plus "or name your own", connects steps with a hand-drawn line you "follow", and parks threads you don't pick "for later" instead of discarding them. It's quiet, with a lot of whitespace.
- **Julia's FigJam moodboard** is the model for the *look and feel*: cozy, illustrated, lo-fi desk scenes, warm afternoon light, analog objects and a slow ritual. **The visual design follows the moodboard.**

## 3. Goals and non-goals

**Goals**
- Guide someone from "I have a vague wish for the year" to a finished board in one sitting (~20–30 min), or across a few short sittings.
- Make sure the centre goal is **broad**, so the structure underneath it works.
- Feel calm, warm and handmade, so finishing feels rewarding rather than like a chore.
- End with an artifact people want to keep: a printable poster and a phone wallpaper.
- No accounts. The only backend is one small function for AI suggestions.
- Ship mid-January 2027 (resolution season runs all month), with time to tune the signature moments.

**Non-goals (v1)**
- Daily routine tracking, check-ins, reminders, diary.
- Accounts, sync across devices, share links.
- Multiple boards per person (one board, replaceable).

## 4. Who it's for

- **Primary:** someone making a New Year's resolution who wants more structure than "go to the gym more", but who has never heard of the Harada Method.
- **Secondary:** people who already know the Mandalart and want something nicer than a spreadsheet or a Canva template.
- **Portfolio audience:** hiring managers and designers. They'll spend 2–3 minutes, so the first 30 seconds have to show taste.

## 5. Experience principles

1. **One question at a time.** Never show 81 empty boxes. The board stays hidden until you've written your goal and sub-goals, then reveals itself one section at a time.
2. **Write first, examples underneath [Decided].** The text field is always the main action. A few examples sit below it for anyone who's stuck, and tapping one fills the field so it can be edited. Nobody faces a blank page, but the words are theirs.
3. **Broad to specific.** Each step is more concrete than the last, and the copy, examples and AI all reinforce that.
4. **Park, don't pressure.** Fewer than 8 is fine. Skipped things wait quietly "for later". Nothing is ever lost.
5. **The work is the progress bar.** No stepper or percentage. In the questions, your answers collect along the line; on the board, you watch the page fill in.
6. **Calm motion.** Animation explains and rewards. It never shows off, and it never makes you wait to type. *(Lesson from the echo prototype: one quiet move beats eight busy ones.)*
7. **Earn the finish.** Completing the board should feel like a small ceremony.

## 6. User flow

### 6.1 Overview

```
            ┌──────────────── returning visitor: "Welcome back. Continue your board?" ─────────────┐
            │                                                                                        ▼
Landing ─► 1. The heart ─► 2. Sub-goals ─► 3. The spread ─► 4. Actions, one ─► 5. The whole ─► 6. Keep it
           (broad goal)    (up to 8)       (transition)     sub-goal at a time    board          (export)
                                                            ◄── loops per sub-goal ──►    (stamp, edit)
```

**The whole experience is a journal open on a desk [Decided].** Two spreads, joined by a page turn:
- **Spread 1, the letter (steps 1–2) [Decided]:**
  - **Left page, static:** *"Dear 2027,"* and one short line on what the site is for: "Let's set one big goal for the year and figure out the small steps to get there." Both are handwritten. It doesn't change during spread 1.
  - **Right page, top to bottom:** the question ("What's your biggest goal?"), the field, ideas, then Next at the bottom.
  - After "Next": your goal moves to the top of the right page, and the question becomes "What would make it happen?" with up to eight sub-goals. Confirming turns the page. No board yet.
  - *(Replaces the earlier "letter that writes itself" idea.)*
- **Type rule [Decided]:** the user's own words (goal, sub-goals, actions) are in the handwriting; the journal's questions, buttons and suggestions are in Garamond, so it's always clear which words are yours.
- **Lists [Decided]:** everything you add stacks vertically, one item under the next.
- **Suggestions [Decided]: the arrow list** ("→ A calmer, slower year") under a small "Ideas" label, in two columns, on every page (goal, sub-goals, actions). Same pattern everywhere; **up to four at a time** (user test: six pulled attention away from the prompt); tapping one adds it. The pill chips were dropped as generic. (Other explorations kept for reference in `prototypes/ideas-explorations.html`.)
- **Navigation rule [Decided]:** Back and Next always sit at the very bottom of the page, Back on the left and Next on the right, with the count between them. That's where people expect them.
- **Going back across the page turn [Decided]:** Back on the first square turns the page back to the letter (the left page lifts and folds over to the right). Anything already written on the board is kept and restored when the page turns forward again.
- **The page turn:** when the sub-goals are done ("turn the page →"), the right page turns over like a real page.
- **Spread 2, the board (steps 3–5):** the left page shows the board (the centre section first, then one quadrant at a time); the right page guides you through that quadrant's question.
- **Between quadrants [Open]:** A) stay on this spread and follow the line on the left page (default), or B) turn a page for every quadrant, so each gets its own spread. Both are in `prototypes/flow.html`.
- **Mobile:** one page at a time. The page turn becomes a simpler page-change animation. *(Not a focus for now.)*
- **Desktop sizes [Decided]:** the desk is one composed illustration that scales with the window, designed at 1440×900, from 0.7× (small laptops) up to 1.5× (large monitors). The planks and fairy lights extend past the edges so ultra-wide screens never show a bare edge, and a few extra objects (headphones, an envelope) appear only on wide screens.

### 6.2 Step by step

#### 0 · Landing
- **What you see:** a quiet page. The name, one line ("Turn one big wish for 2027 into sixty-four small steps."), and a single **"begin"** link.
- **Secondary:** "how it works" opens a short explainer (3 sentences plus Ohtani's board as a real example). "Continue your board" appears if one is saved in the browser.
- **Why:** like Untangle, the first screen asks nothing of you except to start.

#### "How this works" [Decided]
- A paper-tag button in the **top-right corner** on every screen, labelled "How this works".
- It opens a popup (a paper card over the dimmed desk) that introduces the method to newcomers:
  1. **The method:** from Japanese coach Takashi Harada, it turns one big goal into small things you can do every day. A small "1 big goal → 8 areas → 64 small actions" row shows how it trickles down.
  2. **Shohei Ohtani's chart:** at 16, in high school, his goal was to be the top draft pick of eight pro teams. Two miniature grids show his goal with its eight areas (body, control, sharpness, speed 160 km/h, pitch variety, mental strength, character, luck) and, linked by an ink arrow, what he wrote for his **body** (body care, take supplements, front squat 90 kg, back squat 130 kg, flexibility, stamina, range of motion, rice: 7 bowls at dinner and 3 at breakfast). Body replaced luck after the user test: it's more concrete and reads as daily actions.
  3. **In this journal:** "We'll walk you through it, one step at a time": write your one big goal; name three to eight areas; turn the page and write small actions for each. Then: your whole year fits on one page, to save as a poster or wallpaper, and the journal is saved in this browser only.
- Closes with ×, "Got it →", Esc, or a click outside. Built on the native `<dialog>`, so focus is trapped and returned.
- **Sources** (for the case study, not shown in the UI): [Harvard Gazette, Feb 2026](https://news.harvard.edu/gazette/story/2026/02/crush-your-goals-the-ohtani-way), [Lean Blog](https://www.leanblog.org/2018/05/shohei-otani-takashi-harada-and-norman-bodek/), [MyLifeNote](https://blog.mylifenote.ai/harada-method-template/). Sources differ on two details: Harvard translates the eighth area as "karma" rather than "luck", and some credit the chart to his coach Hiroshi Sasaki, who built on Harada's method. The popup sticks to the facts all sources share.
- **Open:** should it also open automatically on someone's first visit?

#### 1 · The heart (the broad centre goal)
- **Left page:** "Dear 2027," and the one-line introduction (static).
- **Right page, top:** "What's your biggest goal?" / "Think big. Details come later."
- **Write first [Decided]:** a text field under the question is the main action, written in the handwriting style so it feels like writing in the journal.
- **Examples at the bottom of the right page:** a short list of broad goals, e.g. "A calmer, slower year" · "Feel good in my body" · "Closer to the people I love" · "Feel calm about money" · "Make things every week" · "A year of firsts". Tapping one fills the field, and the user can edit it. *(Replaces the theme chips: fewer words, one less step.)*
- **Broadness check [Later, not v1]:** if the goal looks narrow (a number, a date, a single task, e.g. *"run a half marathon in March"*), a gentle note appears: *"That sounds like a great step. What's the bigger thing it's part of?"*. It offers 2–3 broader rewrites ("A strong, healthy body", "Become a runner") and a **"keep mine"** option. It never blocks the user. The narrow idea can be carried forward as a first sub-goal.
- **Commit:** Enter or "Next →". The goal moves to the top of the right page, where it stays as context for the sub-goals.

#### 2 · Sub-goals (up to 8)
- **Right page:** the goal sits at the top; below it, "What would make it happen?" / "Up to eight."
- **Write first [Decided]:** a text field that stays focused, so you can type, press Enter, and type the next one. Each sub-goal inks into a growing list with a quiet count ("3 of 8"). No board yet.
- **Examples at the bottom of the right page:** example sub-goals that suit the goal (hand-written, §10). Tapping one adds it, and it can be edited after.
- **Edit and remove:** tap a filled slot to edit it; × removes it (with undo).
- **Confirm and turn [Decided]:** "Turn the page →" unlocks at **3** sub-goals; up to 8 are allowed. Confirming turns the page to the board.

#### 3 · The reveal, then follow the line [Decided: option C]
The echo was too busy. Of the three calmer options prototyped (`prototypes/spread-options.html`), Julia chose **C · Follow the line**, because it lets you focus on one quadrant at a time.

1. **Turn the page, then reveal the centre section [Decided: page turn]:** the right page turns over. On the new left page, the centre 3×3 appears and your goal and sub-goals ink into it, the goal first and then clockwise. This is the first time the user sees the board, so it should feel like *"oh, this is what I made"*. Nothing flies across the screen.
2. **Show the rest as outlines:** the eight surrounding quadrants appear as faint dashed pencil outlines, so you can see the shape of what's ahead without it being filled in.
3. **Follow the line:** an ink line draws from the chosen sub-goal out to its quadrant and the camera follows it. The sub-goal is written in the middle of the quadrant.

**Zoom level [Decided: less zoomed than the first prototype]:** at 2.6× the quadrant looked oversized and plain. The camera now sits at about **1.75×**: the active quadrant is comfortable to type into, and the neighbouring quadrants peek in at the edges as context. The space around the quadrant holds the question, the suggestion chips and moodboard details, so the view never looks empty. To be tuned in the flow prototype.

#### 4 · Actions, one sub-goal at a time
- **Order [Decided]:** start at sub-goal 1 (top left) and go **clockwise** by default. "next →" always follows the line to the next quadrant clockwise.
- **Move around freely [Decided]:** click any square on the board (left page) to follow the line there; from the whole-board view every square is clickable. The mini-map was removed as repetitive. Quadrants you skip are shown as **"waiting for later"**, never as unfinished.
- **Right page, top to bottom [Decided]:** one prompt, "What actionable things can you do for *Sleep*?" (the sub-goal handwritten, like filling in a blank); a field and a growing list of what you've written (removable); ideas at the bottom with "More ideas"; then Back · count · Next.
- **Board:** the camera rests on that quadrant (§6.2, step 3), with the sub-goal in the centre and 8 action slots around it. The question and chips sit beside it on desktop, and above it on mobile.
- **AI ideas [Decided]:** this is where AI lives. A small "✦ a few ideas" row suggests actions tailored to *both* the goal and this sub-goal. Tap one to write it into the next empty cell, or write your own. "↻ more ideas" fetches a fresh set.
- **Never required to fill all 8 [Decided]:** "next →" is always available, from the first action on. All 8 filled → a **pressed flower** is pressed into its corner. Fewer than 8 → the quadrant stays open for later, without a flower.
- **Between blocks:** *"Lovely. Where to next?"* The waiting sub-goals are chips, plus a quiet **"take a pause"** link (everything is saved, and you can come back anytime). The camera pulls back to the centre section, then follows a new line out to the next quadrant.

#### 5 · The whole board
- When the last block is done (or the user chooses "see my board"), the camera pulls back to the full board.
- **The stamp** presses onto the page and the lamp warms up.
- **Free edit mode:** tap any cell to edit it. Zoom between the whole board and a single block.
- Blocks with fewer than 8 actions look intentional, not broken (see §7.7).

#### 6 · Keep it
- **Export:** poster (A4/Letter PNG or PDF) and phone wallpaper (1179×2556 PNG), ready immediately. **Unfinished boards can be exported [Decided]**, and empty cells show as faint dots.
- **Saved:** a gentle note that the board lives in this browser only, plus the export as the safe copy.
- **"begin a new board"** (with a confirm, since it replaces the current one).

## 7. User experience considerations

### 7.1 Blank-page anxiety
Writing goals from nothing is the hardest part, and the first place people drop off.
- Writing comes first on every step; examples (and, in the quadrants, AI ideas) sit underneath for anyone who's stuck.
- Examples are written to be *edited*, not just accepted. They fill the input instead of committing straight away.

### 7.2 Keeping the centre broad
The method only works if the centre is a direction, not a task. If the centre is "run a half marathon", the 8 sub-goals collapse into training details.
- Example goals model the right level ("A strong, healthy year", not "Lose 5kg").
- The helper text says it plainly: "Think big. Details come later."
- Later (not v1): an AI broadness check that catches narrow goals and offers broader rewrites, without blocking.
- A narrow goal isn't wasted: it can become the first sub-goal.

### 7.3 The right level at every step
- Copy, helper text and AI prompts each describe their level: goal = *a direction*, sub-goal = *an area*, action = *a verb you could start this week*.
- AI suggestions for actions should start with a verb and be small enough to do this week ("Lights out by 10:30", not "Sleep better").

### 7.4 Length and fatigue
Up to 73 entries is a lot.
- "Fewer is fine" is said out loud, at every step.
- Tappable suggestions make most entries a tap plus a small edit.
- Natural pause points after each block, with autosave and "take a pause".
- The board is the progress indicator, so the effort feels visible and rewarding.

### 7.5 Orientation
- **Phase 1:** the trail and the growing list ("3 of 8") show progress without a board.
- **Phase 2:** the board shows which quadrant is active, the others show as filled or pencil outlines, and a breadcrumb reads *heart → sleep*.
- Untangle-style trail: previous steps stay visible but dimmed, so you can see where you've come from.
- Waiting sub-goals are always listed, so nothing feels forgotten.

### 7.6 Control and reversibility
- Every entry can be edited by tapping it, at any point.
- Removing has undo. Starting a new board asks for confirmation.
- Going back is free. The user can click any earlier step on the trail.

### 7.7 Fewer than eight
- Empty sub-goal slots and empty blocks stay soft and quiet, as "room to grow", not as error states.
- The export looks intentional with gaps: empty cells show a faint dot, never a red outline or "incomplete".

### 7.8 Motion and pacing
- Motion has a job: **ink-in** confirms an entry, **the reveal and the line** explain the structure, **flowers** reward a finished block, and **the stamp** marks the end.
- Camera moves are slow and simple (one pan or zoom at a time), never several things flying at once.
- The input is ready immediately. You never wait for an animation to finish before typing.
- Long moments (the reveal, the stamp) can be skipped with a click or any key.
- `prefers-reduced-motion` replaces every moment with a short fade.

### 7.9 Tone of voice
- Warm, brief and encouraging, like a friend who journals.
- **Fewest words possible [Decided]:** no step labels, breadcrumbs, quote marks or repeated context. The letter (spread 1) and the board (spread 2) already show where you are, so the right page only asks.
- Never judgmental. No "incomplete", "failed" or streaks. Not productivity-bro, not mystical.

### 7.10 AI: trust and failure
- Suggestions are **offers**. They never fill the board without a tap, and they're always editable.
- Loading looks calm: three soft placeholder chips, never a spinner.
- If AI is slow (>4s) or fails, the hand-written examples quietly take over. No error message unless nothing at all is available.
- The suggestions match the product's voice and level (§7.3). The prompt is tuned for this.

### 7.11 Privacy
- Goals are personal. The board is stored only on the user's device.
- AI requests send only the text needed (goal, sub-goal), aren't stored, and aren't logged.
- This is said plainly once, in "how it works" and near the AI chips: *"Your board stays on this device."*

### 7.12 Returning
- Resume exactly where you left off: same step, same block.
- Browser data can be cleared, so finishing nudges an export as the safe copy.

### 7.13 Mobile
- One question per screen suits mobile naturally. The trail runs vertically.
- A 9×9 board at 390px is too small to type into, so you work **block by block** and pinch out (or tap "whole board") for a read-only overview.
- Chips wrap, and the input sits above the keyboard.

### 7.14 Accessibility
- Full keyboard path: Tab through chips, Enter to choose, arrow keys across the board.
- Pillar colours are never the only signal; each block also shows its sub-goal name.
- Text contrast of at least 4.5:1 on paper. Visible focus rings in terracotta.
- Screen readers announce each step's question and the board's progress ("Sleep: 5 of 8 actions").

## 8. Signature moments [Decided: all must-haves]

| Moment | Job | Status |
|---|---|---|
| **Ink-in** | Confirms an entry: words soak into the paper | Approved (`prototypes/moments.html`) |
| **The reveal + follow the line** | Explains the structure: the centre section appears, then a line leads to each quadrant | Echo rejected (too much). Option C chosen; zoom lowered to ~1.75× with pencil-outline neighbours (`prototypes/spread-options.html`, tab C) |
| **Pressed flowers** | Rewards a finished block | Approved. Final flowers should be Julia's own illustrations |
| **The stamp** | Marks the end; the lamp warms up | Approved. Final stamp artwork TBD |

## 9. Visual direction

**The moodboard leads [Decided].** Untangle shapes the flow, not the look.
- **Concept [Decided]: the desk scene.** An open journal on a warm wooden desk, seen from above, with analog objects around it (record player, tea with rising steam, plant, glasses, polaroid, pencil, fairy lights). The journal *is* the interface. Compared in `prototypes/illustration-concepts.html`.
- **Atmosphere:** cozy, lo-fi, warm afternoon light. The page is a journal on a desk: cream paper with grain, a soft desk-lamp glow, and analog objects (pressed flowers, stamps, washi tape, a cup of tea).
- **Richness:** fuller than Untangle. Texture, light and small illustrated details fill the space around the questions and quadrants, so no view feels plain (see the zoom note in §6.2, step 3).
- **The line:** a hand-drawn ink line ties the steps and quadrants together. It's the one idea borrowed from Untangle visually.
- **Illustration:** the flowers, the stamp and any desk details should be original illustrations (ideally Julia's own) in the moodboard's style. The site must not copy the moodboard images themselves.
- **Palette:** paper `#F6EEE1`, ink `#3B2F2A`, sage `#9CAF88`, terracotta `#C8714E`, honey `#D9A441`, dusty blue `#8FA3B0`, plum `#8C6A7C`, moss `#6F7D4E`, clay `#B88A6A`, rose `#D4A5A0`.
- **Type [Decided]: two styles only.** One printed serif for everything (questions, buttons, chips, the board) and one handwriting for anything handwritten (the letter, the stamp). No italics, no bold, no all-caps labels. Three sizes: 28 / 17 / 14px (24px headings on mobile).
- **Typefaces [Decided]: EB Garamond** (print) + **Reenie Beanie** (handwriting). Fraunces + Caveat were dropped as generic AI-design defaults. Sizes with Garamond: 31 / 19 / 15px (26px headings on mobile); letter handwriting 34px, "Dear 2027," 65px.
- **Illustration rules, from the moodboard audit (`docs/moodboard-audit.md`) [Decided]:** ink outlines with a slight wobble on every object; textured, shaded fills (never flat); a slight three-quarter top-down view; drawn wooden planks in muted honey-brown; cozy clutter that overlaps; decorated journal pages; warm, faded colour with lots of sage; golden directional light with cast shadows.
- **Final art [Decided]:** keep refining the code-drawn desk (first iteration from the moodboard audit is the base). Julia will direct refinements.
- **Page details [Decided]:** a coffee ring and a pressed daisy held by washi tape on the letter page. No pencil botanical sketches (they looked AI-generated).
- **Dark mode (later):** "rainy night", taken from the rain-on-window frame.

## 10. Content

- **Themes:** 8 broad themes (§6.2, step 1), each with 3 example goals.
- **Example library (fallback for AI):** for each theme, 10–12 example sub-goals; for common sub-goals (sleep, movement, food, money, friends, learning, creativity, rest…), 10–12 example actions. Hand-written in the product's voice.
- **Example board:** Ohtani's chart, in "how it works".

## 11. AI suggestions [Decided, with fallback]

- **Where [Decided]:** action suggestions inside the quadrants (step 4). Steps 1–2 use hand-written examples. The broadness check is a later idea.
- **Front end first [Decided]:** v1 is built with **mocked suggestions**: hand-written ideas per sub-goal, returned after a short fake delay, behind the same interface the real function will use. No API key is added for now.
- **Later, how:** one Vercel serverless function (`/api/suggest`) calls the Claude API (Haiku 5.5, which is fast and cheap for short lists). It takes `{ level, goal, subgoal?, existing[] }` and returns 6 short options as JSON. It avoids repeating what's already on the board.
- **Guardrails:** API key in a Vercel environment variable; per-IP rate limit; short max output; monthly spend cap.
- **API key [Decided]: Julia's personal key only, added by Julia later. No other key, under any circumstances.**
- **Fallback:** if AI takes too long to get right, ship with the hand-written library only. Even with AI, the library covers failures and timeouts.

## 12. Saving and export [Decided: no accounts]

- Autosave to localStorage on every change, including the current step, so you resume exactly where you were.
- Export a poster and a wallpaper rendered from the same board component (e.g. `html-to-image`).
- Data model: `{ goal, subgoals: [{ title, colour, actions: string[≤8] }] (≤8), step, createdAt, updatedAt }`.

## 13. Layout and responsive

- Every screen must work at **1440px** and **390px**.
- **Desktop, phase 1:** the question trail runs horizontally along the line. No board.
- **Desktop, phase 2:** the board takes the stage at about 1.75× on the active quadrant, with the question and chips beside it.
- **Mobile:** the trail runs vertically, one step per screen. In phase 2 the active quadrant fills the width, with the question above it and the next quadrant's outline peeking below.

## 14. Technical plan [Proposed]

- **Stack:** Vite + React + TypeScript, Motion for animation, plain CSS with tokens.
- **Backend:** none for now. Later, one Vercel function for AI suggestions, added once Julia provides her personal key.
- **Hosting:** Vercel Hobby, personal account. Repo `juliaachuu/<name>` on personal GitHub.

## 15. Success

- **Users:** % who set a goal → reach the spread → finish at least one block → export. Median time to finish.
- **Portfolio:** a visitor understands the idea and feels something within 30 seconds. The case study can show the journey: moodboard → PRD → prototypes → shipped product.

## 16. Open questions

1. **Between quadrants:** follow the line on the same spread (default), or turn a page for every quadrant? Try both in `prototypes/flow.html`.
2. **The reveal:** do the goal and sub-goals ink into a pencil-drawn centre section (recommended), or should the trail itself fold into the board?
3. **Name: tabled (2026-12-30). Remind Julia before the visual system milestone.** Ideas so far: *Sixty-Four*, *Open Window*, *Lamplight*, *Paper Year*, *Small Steps*.
4. **Personal Anthropic API key:** Julia adds it later. Until then the front end uses mocked suggestions.

**Resolved:** v1 is the board only; guided, then free editing; no accounts; tactile journal look; mid-January timeline; all four moments are must-haves; AI suggestions with a hand-written fallback (2026-12-29/30). Ink-in, flowers and stamp approved; echo rejected as too much (2026-12-30). Follow the line (C) chosen, with "next" always available and a less zoomed camera; board hidden until the questions are done; moodboard leads the visual design and Untangle shapes only the flow; flexible minimums (2026-12-30). Clockwise from quadrant 1 with free movement; AI suggests actions inside quadrants; broadness check moved to later; unfinished boards can be exported (2026-12-30). Desk scene chosen; the experience is a book: spread 1 "Dear 2027," + questions, page turn, spread 2 quadrant + guiding question (2026-12-30). Two type styles only and minimal copy; EB Garamond + Reenie Beanie; keep refining the code-drawn art; coffee ring + taped pressed daisy, no pencil sketch (2026-12-30). Write first with examples underneath; spread 1 is written straight into the "Dear 2027," page, left page asks, right page is where you write; then sub-goals; the user's words in handwriting; the self-writing letter is dropped. Later: the left page is a static "Dear 2027," introduction and the question sits at the top of the right page; lists stack vertically (2026-12-30).

## 16b. Desk microinteractions [Decided: first five built]
Quiet, optional details that add fun without distracting from the journal. Research and further ideas in `docs/interaction-ideas.md`.

| Object | Hover | Click |
|---|---|---|
| Record player | the tonearm nudges toward the record | the arm swings on, the label spins, soft lo-fi chords and vinyl crackle fade in; click again to stop. **The only sound on the site, off until chosen.** |
| Candle | the flame flickers faster | it goes out with a curl of smoke and the glow fades; click to relight |
| Mug | the steam thickens | a sip lowers the coffee; once empty, the steam stops and a click refills it |
| Plant | the leaves rustle | a rustle; it also grows a small new leaf each time a square gets its first action |
| Polaroid | lifts slightly | flips over to a handwritten note on the back |

Rules: every interactive object reacts on hover; keyboard-reachable with labels; reduced motion removes the motion; the music is placeholder (generated in the browser) until a real lo-fi track is chosen.

## 16c. Launch checklist (MVP)
| # | Item | Status |
|---|---|---|
| 1 | Saving progress: autosave in this browser on every change; "Welcome back" on return with Continue / Start over (with a confirm) | ✅ Built |
| 2 | Saving the board: "Save as a poster" (1800×2400) and "Save as a phone wallpaper" (1179×2556, top kept clear for the clock), drawn in the journal's style, unfinished boards included | ✅ Built |
| 3 | 404 page: a torn-out journal page, "This page isn't in the journal.", link back | ✅ Built |
| 4 | Tab icon (pressed daisy), home-screen icon, page title and description | ✅ Built |
| 5 | Link previews: 1200×630 image of the desk and open journal; Open Graph and Twitter tags. The site address is filled in at deploy time from the production domain, so renaming the site keeps previews correct | ✅ Built |
| 6 | Mobile layout (below) | ✅ Built |
| 7 | Safari (WebKit) and Firefox: journey, saving/restoring, start over, export, Back page turn, desk interactions | ✅ Tested; fixed the polaroid flip and candle in Safari, and Firefox refilling fields after "start over" |

Also: the prototype controls (Restart, Skip to board, Page turn per square) only appear with `?proto` in the address, so visitors never see them.

### User test round 1 (2026-12-30) [Built]
| Feedback | Change |
|---|---|
| On arrival, people didn't know what to do or what the site was for | A small hand-drawn sketch on the letter page shows what you'll make: "one big goal", "eight areas", "64 small steps". Other options considered, not built: open "How this works" on the first visit; a closed-journal cover with a title and "Open" |
| Too many ideas; people read them instead of thinking | Four at a time on every page (was six) |
| No sign that Enter adds an entry | A small "enter ↵" keycap at the end of each field. It appears once there's text, and tapping it does what Enter does (useful on phones) |
| "How this works" could explain more | Rewritten: the 1 → 8 → 64 row, Ohtani's body area instead of luck, and "In this journal, we'll walk you through it" steps |
| Fewer than eight sub-goals made the square board look unfinished | **The board is now a round mind map**: the goal in a circle in the middle, one branch per sub-goal spaced evenly around it, and a twig for each action. It looks whole with three branches or eight. The active branch shows its empty spots as faint dots and the others step back; the whole-board view and the saved poster/wallpaper show only what's written. Fewer branches get bigger words |
| Scattered daisies and leaves around the desk looked flat and AI-made | Removed. The taped pressed daisy on the page stays |
| Page numbers and the bookmark ribbon did nothing | Removed |

Next on the list: font loading polish, an accessibility pass, a performance check on older laptops, a privacy line ("Your board stays on this device"), edge cases, privacy-friendly analytics, credits, a custom domain, print styles, and AI suggestions.

### Mobile layout [Decided]
- One page at a time, in a clear order: a compact header ("Dear 2027," and the short intro, divided from the rest), then the question, the field, your list, and ideas (up to four, tap-friendly rows).
- **Back and Next sit in a bar pinned to the bottom of the screen**, so they're always in thumb reach (still the "nav at the bottom" rule).
- On the board, the camera frames the active branch of the mind map at full width; you move between branches with Back and Next.
- "How this works" scrolls with the page instead of floating over content; desk decorations that would overlap the page are hidden.

## 17. Milestones [Proposed]

1. ✅ Prototype the signature moments (`prototypes/moments.html`).
2. ✅ Pick the spread: follow the line (`prototypes/spread-options.html`).
3. 🔄 **Flow prototype** (`prototypes/flow.html`): the book, the question trail (themes, example goals, sub-goal chips), the centre reveal, and following the line into quadrants at the new zoom, with hard-coded suggestions and moodboard styling.
4. **Visual system:** tokens, type, paper texture, board component.
5. **Build the guided flow** end to end with autosave.
6. **AI suggestions:** mocked first (front end only); the real `/api/suggest` once Julia adds her personal key.
7. **Whole board + free edit + mobile block-by-block.**
8. **Export.**
9. **Polish and ship:** reduced motion, landing, "how it works", final flowers and stamp art.
