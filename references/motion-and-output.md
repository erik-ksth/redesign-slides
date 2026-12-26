# Motion, light and delivery

Use the existing runtime and keep the deck readable in a settled frame. Choose effects in response to what a presenter needs the audience to notice.

## Choreography

- Let a cover unfold one idea at a time. Try the identity first, then the title by line, one supporting sentence, a hero object, grouped metrics and the footer. For a deliberate opening, try 450–600 ms between title lines, about 700 ms per line, and 300–400 ms between related metrics. Shorten the sequence for repeated navigation. Adjust to the speaker and test replay.
- Give the object a physical action. Book leaves pivot at a shared spine and fold together when leaving. A paper bag stands up over a contact shadow, handles lift, then its mark appears. Keep parts attached. Reverse the appropriate action for the exit.
- On interior slides, reveal related labels and values together. Grow bars from a shared baseline to their true scale. Let comparisons stay visible together. Introduce the changed row after the shared fields.
- As a starting point, use eased entrances around 350–550 ms and exits around 180–300 ms with small offsets. A closing object may need longer. Reverse travel when navigating backward. Avoid two readable headlines competing during a change.
- For HTML, isolate transforms on the right wrapper. Cancel stale animations and guard completion callbacks when users jump or press keys rapidly. Set inactive slides to hidden for accessibility. Respect reduced motion, render the final state for print and prevent a first-frame flash. Test forward, back, skip, replay, notes, overview, printing and any existing shortcuts.

## Optional window light

When a product needs a sense of place, try a dark or warm base, a directional gradient, softly separated pane shadows and a falloff toward the text. Clip the light at the wall and tabletop and change its angle at that join. Add a restrained contact shadow. Optional blurred foliage and static fine grain can soften the geometry. Use the same light direction on the subject.

For a self-contained HTML deck, draw the surface once at high resolution on a canvas behind the content. Use a fixed seed for repeatable texture. Animate only a subtle, one-time change of position or opacity. Compare cover strength with a much weaker data-slide version. Check contrast after compositing. Reuse the same final artwork for slide backgrounds in other outputs and visually check its brightness and crop.

## Formats

- An HTML presentation can contain inline SVG, Canvas, embedded licensed fonts and custom transitions. Verify offline behavior when promised.
- In editable PowerPoint, preserve text, tables and feasible chart elements as native objects. Flatten only complex art where appropriate. Use supported transitions and disclose differences from browser motion. Check a rendered export for font substitutions and line breaks.
- For requested stills, render the final state without controls or overlays at the intended recording size. For a matched set, check slide order, page count, layout and background across every deliverable.
