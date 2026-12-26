---
name: redesign-slides
description: Redesign existing slides or build a polished presentation from supplied material, especially when the deck feels generic, AI-generated, text-heavy, hard to scan, or needs better grouping, data graphics, or entrance and exit animation. Use also for a slide makeover critique or a before-and-after design breakdown for video.
---

# Redesign slides

Give the audience a clear way to recognize the topic, find the important evidence and understand what follows. Build on the strongest parts of the supplied design. Work independently of installed slide themes.

## Start with the actual deck

- Locate the intended version. Inspect the rendered cover, a dense page, a result and the close. Check notes, controls and the source of editable elements. For a small edit, change the requested area and its immediate dependencies. For critique, explain and illustrate the recommendation without silently editing the deck.
- Keep the user's chosen format, language, branding, slide count, working controls and signature artwork unless the brief changes them. Keep existing companion outputs in sync when they are part of the requested deliverable. Preserve the original for a comparison. For a new deck, use the audience, purpose and source material to choose the visual direction.
- Identify the question each slide answers, the evidence to retain and the intended first, second and third points of attention. If several items compete, resolve the order before adding decoration. When the user is exploring a look, show a small number of distinct treatments on the same representative page.
- For a long or dense deck, optionally run `python3 scripts/slide_inventory.py "deck.html"` from this skill directory. It reads static HTML or PPTX locally. HTML uses top-level `section` elements and skips a paired `original` set by default. Use `--html-class original` to inspect that set. Compare a pair with `python3 scripts/slide_inventory.py "before.pptx" "after.pptx"`. Inspect changed numbers and dense outliers. Counts are approximate, especially with builds, diagrams, multiple scripts or languages. They are never quotas or proof of accuracy.

## Make the message easier to see

1. **Edit the text.** Replace a vague topic title with a supported finding, a useful question or the decision at hand. Use a short description only if it supplies something new. Combine repeated callouts. Preserve required wording, attribution, definitions, units, denominators and uncertainty. Keep technical detail and complete matrices in accessible notes or a requested appendix. If copy is locked, leave it intact and solve the density with layout or staged reveals.
2. **Group by meaning.** Remove repeated pills, icon tiles, borders, glowing accents and enclosing panels when they add no information. First try aligned columns, whitespace and a fine rule. Restore a quiet tinted surface when it keeps a label, example and explanation together or makes alternatives easier to compare. If stripping the surface makes it harder to match a label with its content, keep it.
3. **Keep context in view.** A short running section name at top left can replace a crowded line above the headline. Keep pagination stable. A cover can lead with the brand and interior pages can use a discreet corner wordmark. Keep required footer text. Avoid naming the same section three times.
4. **Choose a color strategy.** For one comparison, use a restrained base, readable text and one selective accent. For parallel subjects, give each a distinct accent and a related panel tint. Carry that mapping through diagrams, examples and findings. Reinforce it with words or symbols so a grayscale view still works. Use accent color consistently for focus, status or category.
5. **Use type deliberately.** Pair a distinctive, legible display face with plain body type and aligned tabular digits. Check actual glyphs in every language, intentional line breaks, fallback metrics and projection size. If asked for unusual type, explore the user's preferred source, such as Free Faces, and check the font publisher's embedding terms. Keep an established pairing when it works.
6. **Build one subject-specific visual idea.** A folded page can introduce an education deck, then reappear as exam papers or lecture sheets. A retail bag can lead into paired receipts. Pick an object that explains this subject. Use depth, material and light sparingly and leave a quiet field for copy. Avoid copying either example into unrelated work.

## Match the visual to the audience's question

| Audience task | Treatment | Quick test |
| --- | --- | --- |
| Find the largest response | Sort comparable categories, lay out proportional bars from zero, label ends and emphasize the leader. Preserve a meaningful natural order when needed. | Hide values and the answer in the title. Can viewers still pick the leader? |
| Compare periods | Show the key rate with its baseline, align columns and put changes alongside the measures. | Check percent versus percentage points, signed change, rounding and sample size. |
| Compare versions | Align the same fields in the same order and accent only what changes. | Can viewers identify the change without rereading both versions? |
| Learn a process | Pair a concrete example with a short sequence. Use branches for parallel services. | Can a viewer trace one real input to an outcome? |
| Interpret research | Lead with the finding. Show the relevant comparison and mark comparable groups. Keep the full data available. | Separate baselines, subsets, forecasts and measured outcomes. Avoid inferring causation from a survey. |

For animation, atmospheric backgrounds or cross-format output, read [motion-and-output.md](references/motion-and-output.md). For a tutorial, comparison video or staged transformation, read [breakdown.md](references/breakdown.md).

## Verify and hand off

Review the actual rendered pages at presentation size and as thumbnails. Check the busiest page, longest title, translated scripts, contrast over art, chart scale, clipping and overlap. Compare figures, captions and sources against the input. Confirm that condensed evidence remains retrievable. Recheck edits in each requested format. If a test cannot run, say what remains unverified.

Return the working artifact or the requested critique. Summarize the most important decisions and mention any moved information, added illustrative examples, format differences and actual controls. Keep audience-facing slides free of editing instructions.
