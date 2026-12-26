# Redesign Slides

A Codex skill for improving an existing presentation and explaining the changes on camera. It helps you decide what viewers should see first, which details belong together, and what to show next.

## Install

For a fresh personal installation, use GitHub CLI with an account that has access to this repository.

```sh
mkdir -p "$HOME/.codex/skills"
gh repo clone erik-ksth/redesign-slides "$HOME/.codex/skills/redesign-slides"
```

If you already have a copy there, compare your local changes before replacing it. Start a new Codex session, attach a presentation or give its path, and try one of these prompts.

> Use $redesign-slides on review.html. Keep the five slides, numbers, and keyboard controls. Save the redesign separately. Show me three background options on the same cover and chart.

> Use $redesign-slides to critique the survey slide in report.pptx. Explain what a viewer can tell with the numbers hidden. Leave the file unchanged.

> Use $redesign-slides to plan a before-and-after video. Keep the data fixed and show one design change at a time. Include a shot list and narration cues.

## How I built the skill

I turned recurring design decisions into questions the agent can answer for each deck. For example, removing every box can separate a label from its example. The skill tries alignment and spacing first, then brings back a light panel if it makes the relationship easier to see. That lets an academic talk and a retail review use the same process while keeping their own visual identities.

| File | Role |
| --- | --- |
| [SKILL.md](SKILL.md) | Guides the initial review, copy edits, grouping, typography, color, visual evidence and final checks. |
| [Motion and output](references/motion-and-output.md) | Covers staged entrances, exits, lighting, reduced motion and differences between HTML, PowerPoint and stills. |
| [Video breakdown](references/breakdown.md) | Gives a sequence for revealing one change at a time and testing whether it helps. |
| [Slide inventory](scripts/slide_inventory.py) | Reads static text locally and flags possible changes to numbers and slide counts. |
| [Agent settings](agents/openai.yaml) | Supplies the display name, short description and starter prompt for Codex. |

The design decisions come from the instructions and the supplied deck. The Python helper only checks content. The repository contains the skill and its documentation. Bring your own slides, fonts and artwork.

## Worked example

Imagine a survey where 68 of 100 people choose delivery cost, 22 choose account creation and 10 choose payment failure. Three identical cards make those answers look equally important. Give each response one stripe of the same width, align the three rows at zero, then hide the numbers. Viewers can now see which answer leads. Reveal the counts and the finding last.

For a retail presentation, a parcel on a sunlit tabletop can introduce the topic. In the five-slide test, the cover used window shadows at full strength. The middle slides used **25%, 21% and 19%** opacity so the data stayed easy to read. The closing slide brought the light back to **38%**. These settings belong to this example. Choose new values against the actual artwork and text.

The HTML test used a 1280 × 720 SVG view box on a centered 16:9 stage with a 2560 × 1440 background. The browser scales the entire composition by the smaller of the available width divided by 1280 and the available height divided by 720. At 1920 × 1080, the scale is 1.5. Text, charts and illustrations keep their relative positions.

## Check a deck

Run the optional helper from the repository root with Python 3. It uses only the standard library and leaves the supplied files unchanged.

```sh
python3 scripts/slide_inventory.py review.html
python3 scripts/slide_inventory.py before.pptx after.pptx
python3 scripts/slide_inventory.py --html-class original comparison.html
```

The HTML reader looks for top-level `section` elements and skips a paired `original` set by default. The PowerPoint reader follows the presentation's slide order. The comparison matches slides by position. In the five-slide test, HTML and PowerPoint had matching word counts on each slide and no flagged numeric differences.

Always inspect the rendered slides too. Generated text, images, native charts and speaker notes can escape the inventory. Confirm units, labels and chart baselines, then test forward, back, replay and reduced motion in the final format.
