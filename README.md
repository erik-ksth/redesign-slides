# Redesign Slides

A Codex skill for improving an existing presentation and explaining the changes on camera. It helps you decide what viewers should see first, which details belong together, and what to show next.

## Hem & Oak · Before and after

I ran `$redesign-slides` on a five-slide checkout review for Hem & Oak, a fictional home goods brand. The two versions use the same example data. Select any screenshot to see it at full size.

| Before | After with `$redesign-slides` |
| :---: | :---: |
| [![Original cover with three dark metric cards](docs/hem-and-oak/cover-before.png)](docs/hem-and-oak/cover-before.png) | [![Redesigned cover with a branded orange parcel and the three metrics beneath the headline](docs/hem-and-oak/cover-after.jpg)](docs/hem-and-oak/cover-after.jpg) |
| [![Survey with equal-sized cards for 22, 68 and 10 shoppers](docs/hem-and-oak/survey-before.png)](docs/hem-and-oak/survey-before.png) | [![Ranked chart showing 68 shoppers cited delivery cost, 22 cited account creation and 10 cited payment failure](docs/hem-and-oak/survey-after.jpg)](docs/hem-and-oak/survey-after.jpg) |

**Try covering the numbers on the survey slide.** Can you still tell which reason came first? Each stripe on the right represents one shopper, so the length of the first row shows how much delivery cost stood out.

<details>
<summary>Compare the other three slides</summary>

| Before | After with `$redesign-slides` |
| :---: | :---: |
| [![Checkout performance spread across a dashboard of cards](docs/hem-and-oak/performance-before.png)](docs/hem-and-oak/performance-before.png) | [![The 59% completion rate beside aligned quarterly figures showing more orders but lower completion](docs/hem-and-oak/performance-after.jpg)](docs/hem-and-oak/performance-after.jpg) |
| [![Cart value table with three separate callouts below it](docs/hem-and-oak/cart-value-before.png)](docs/hem-and-oak/cart-value-before.png) | [![The highlighted row shows a six percentage point drop for carts between $50 and $74.99](docs/hem-and-oak/cart-value-after.jpg)](docs/hem-and-oak/cart-value-after.jpg) |
| [![Two separate checkout panels for a proposed free delivery reminder test](docs/hem-and-oak/proposal-before.png)](docs/hem-and-oak/proposal-before.png) | [![Aligned checkout totals with the new message highlighted, Add $13 for free delivery](docs/hem-and-oak/proposal-after.jpg)](docs/hem-and-oak/proposal-after.jpg) |

</details>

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

The design decisions come from the instructions and the supplied deck. The Python helper only checks content. The Hem & Oak screenshots illustrate one possible result. Bring your own slides, fonts and artwork.

## How the Hem & Oak example works

The orange parcel introduces the brand on the cover and returns on the last slide, where the team proposes a delivery experiment. Both checkout versions show the same total. Highlighting the one new line makes it easy to spot exactly what the team wants to test.

The screenshots show the original paper background from the skill test. In a separate lighting study, I added window shadows at full strength on the cover. The middle slides used **25%, 21% and 19%** opacity so the data stayed easy to read. The closing slide brought the light back to **38%**. Choose values that work with your artwork and text.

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
