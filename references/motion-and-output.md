# Motion, light and delivery

Use the existing runtime and keep the deck readable in a settled frame. Choose effects in response to what a presenter needs the audience to notice.

## Choreography

- Let a cover unfold one idea at a time. Try the identity first, then the title by line, one supporting sentence, a hero object, grouped metrics and the footer. For a deliberate opening, try 450–600 ms between title lines, about 700 ms per line, and 300–400 ms between related metrics. Shorten the sequence for repeated navigation. Adjust to the speaker and test replay.
- Give the object a physical action. Book leaves pivot at a shared spine and fold together when leaving. A paper bag stands up over a contact shadow, handles lift, then its mark appears. Keep parts attached. Reverse the appropriate action for the exit.
- On interior slides, reveal related labels and values together. Grow bars from a shared baseline to their true scale. Let comparisons stay visible together. Introduce the changed row after the shared fields.
- As a starting point, use eased entrances around 350–550 ms and exits around 180–300 ms with small offsets. A closing object may need longer. Reverse travel when navigating backward. Avoid two readable headlines competing during a change.
- For HTML, isolate transforms on the right wrapper. Cancel stale animations and guard completion callbacks when users jump or press keys rapidly. Set inactive slides to hidden for accessibility. Respect reduced motion, render the final state for print and prevent a first-frame flash. Test forward, back, skip, replay, notes, overview, printing and any existing shortcuts.

## Background techniques

Start with the actual headline, artwork and chart positions. Reserve the space that needs even contrast, then use the remaining area to frame the subject. Choose from the cues in the deck. These examples can lead to different treatments even for the same topic.

| Cue | Cover treatment | Adaptation for a dense slide |
| --- | --- | --- |
| An object that belongs in a physical setting | Match the object's light direction. A soft window shadow can place a parcel on a table. A narrow reflection can reveal the edge of a dark object. | Keep the base tone and let the shadow fade before it reaches the text. |
| Paper, fabric or packaging is part of the story | Borrow a fold, torn edge or fine grain from that material. Keep the strongest detail near the object. | Carry the material color through. Drop the texture if it interferes with small type. |
| A distinctive architectural or graphic form | Extend one shape or angle from the artwork into the open space around it. | Confine the form to a margin. Avoid marks that resemble gridlines, bars or trend lines. |
| A strong photograph, dense evidence or strict template | Use the photograph's negative space or a solid brand surface to frame the headline. | Keep the plotting area uniform and check the weakest data color against it. |

For window light, soften the pane edges and let the light change angle at the join between wall and tabletop. Anchor the object with a contact shadow. Add blurred foliage only if it fits the setting. Match any shadows already present in the artwork.

Keep the background on its own layer so its intensity can change without fading text or chart marks. For a self-contained HTML deck, CSS or SVG works for simple shapes. For complex textures, draw once on a high-resolution canvas with a fixed seed. Keep light still during reading. If animating an entrance, check the initial, moving and settled states and provide a static reduced-motion view. For exports, reuse the final artwork behind editable content and verify its crop and contrast.

## Formats

- An HTML presentation can contain inline SVG, Canvas, embedded licensed fonts and custom transitions. Verify offline behavior when promised.
- In editable PowerPoint, preserve text, tables and feasible chart elements as native objects. Flatten only complex art where appropriate. Use supported transitions and disclose differences from browser motion. Check a rendered export for font substitutions and line breaks.
- For requested stills, render the final state without controls or overlays at the intended recording size. For a matched set, check slide order, page count, layout and background across every deliverable.
