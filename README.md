# Redesign Slides

An agent skill for improving an existing presentation and explaining the changes on camera. It helps you decide what viewers should see first, which details belong together, and what to show next.

**New in [v1.1.0](https://github.com/erik-ksth/redesign-slides/releases/tag/v1.1.0) · Automatic background design**

Just ask “Redesign my slides.” The skill now chooses a background for the first draft using your subject, brand and artwork. A retail cover might use soft window light, while a financial chart might keep a solid background so every label stays clear. You can still specify a look or ask to keep your existing background.

## Install

### Ask your agent

Open your project in Codex, Claude Code, Cursor or Google Antigravity. If your agent can run terminal commands, paste this into chat.

```text
Install the redesign-slides skill for this project from https://github.com/erik-ksth/redesign-slides
Then verify that you can load the skill and its reference files.
```

### Install from the terminal

With [Node.js](https://nodejs.org/) and Git installed, open a terminal in your project folder and run

```sh
npx skills add erik-ksth/redesign-slides
```

Select your agent and **Project** when prompted. To use the skill across projects, choose **Global** instead or add `-g` to the command.

```sh
npx skills add erik-ksth/redesign-slides -g
```

### After installation

Start a new chat in the same project, attach your slides and ask “Use redesign-slides to redesign this deck.”

[Update an existing install](#update) · [Try a prompt](#example-prompts) · [Browse releases](https://github.com/erik-ksth/redesign-slides/releases)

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

### Background options

I kept the parcel, type and layout fixed and tried three alternatives to the paper background. Window light puts the parcel on a sunlit table. Torn kraft echoes the packaging, and the postmark suggests a parcel in transit.

| Original paper | Window light |
| :---: | :---: |
| [![Orange parcel on lightly textured paper](docs/hem-and-oak/cover-after.jpg)](docs/hem-and-oak/cover-after.jpg) | [![Soft window and leaf shadows falling behind the parcel](docs/hem-and-oak/window-light.jpg)](docs/hem-and-oak/window-light.jpg) |
| **Torn kraft** | **Postmark** |
| [![A torn paper edge exposes corrugated cardboard behind the parcel](docs/hem-and-oak/torn-kraft.jpg)](docs/hem-and-oak/torn-kraft.jpg) | [![A faded postal stamp frames the parcel](docs/hem-and-oak/postmark.jpg)](docs/hem-and-oak/postmark.jpg) |

These are examples from the original design study. By default, the skill chooses one direction and adjusts it across the deck. To compare alternatives yourself, try this prompt.

> Use $redesign-slides to show me three background options for my cover. Keep the artwork and text in place. Try each option on my busiest chart too, with the effect dialed down so the labels stay readable.

## Update

If you installed with `npx skills add`, check for updates from your project folder. This command leaves your files unchanged.

```sh
npx skills check redesign-slides
```

Save any local edits first. Pick the command that matches your installation to update only this skill.

| Installation | Command |
| --- | --- |
| Current project | `npx skills update redesign-slides -p` |
| Global | `npx skills update redesign-slides -g` |

The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-update) follows the repository's default branch for the commands above. For a fixed version, download the skill ZIP from [GitHub Releases](https://github.com/erik-ksth/redesign-slides/releases).

If you used the earlier GitHub CLI instructions, run `git pull --ff-only` inside your cloned skill folder. For a manual ZIP installation, replace the folder with the new release after saving any edits.

## Example prompts

In Codex, try one of these prompts with a presentation attached or a path to your file.

> Use $redesign-slides to redesign review.html. Keep the five slides, numbers, and keyboard controls. Save the redesign separately.

> Use $redesign-slides to refresh this board report. Keep the approved white background and logo on every slide.

> Use $redesign-slides to critique the survey slide in report.pptx. Explain what a viewer can tell with the numbers hidden. Leave the file unchanged.

> Use $redesign-slides to plan a before-and-after video. Keep the data fixed and show one design change at a time. Include a shot list and narration cues.

## How I built the skill

I turned recurring design decisions into questions the agent can answer for each deck. For example, removing every box can separate a label from its example. The skill tries alignment and spacing first, then brings back a light panel if it makes the relationship easier to see. That lets an academic talk and a retail review use the same process while keeping their own visual identities.

| File | Role |
| --- | --- |
| [SKILL.md](SKILL.md) | Guides the initial review, automatic background choice, copy edits, grouping, typography, color, visual evidence and final checks. |
| [Motion and output](references/motion-and-output.md) | Covers lighting, materials, staged entrances and exits, reduced motion and differences between HTML, PowerPoint and stills. |
| [Video breakdown](references/breakdown.md) | Gives a sequence for revealing one change at a time and testing whether it helps. |
| [Slide inventory](scripts/slide_inventory.py) | Reads static text locally and flags possible changes to numbers and slide counts. |
| [Agent settings](agents/openai.yaml) | Supplies the display name, short description and starter prompt for Codex. |

The design decisions come from the instructions and the supplied deck. The Python helper only checks content. The Hem & Oak screenshots illustrate one possible result. Bring your own slides, fonts and artwork.

## How the Hem & Oak example works

The orange parcel introduces the brand on the cover and returns on the last slide, where the team proposes a delivery experiment. Both checkout versions show the same total. Highlighting the one new line makes it easy to spot exactly what the team wants to test.

For the window light version, I drew soft shadows across the wall and tabletop on a high-resolution canvas. I changed the angle where the surfaces meet and faded the shadows near the headline. The cover used full strength. The middle slides used **25%, 21% and 19%** opacity so the data stayed easy to read. The closing slide brought the light back to **38%**.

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
