# Redesign Slides

Give your AI agent a presentation and ask it to make the main point of each slide easier to see. It can simplify text, redraw charts and choose backgrounds that fit your deck.

| Before | After |
| :---: | :---: |
| [![Hem & Oak cover with an orange parcel and soft window shadows on cream paper](docs/hem-and-oak/cover-before.png)](docs/hem-and-oak/cover-before.png) | [![Redesigned cover with a branded orange parcel and the three metrics beneath the headline](docs/hem-and-oak/cover-after.jpg)](docs/hem-and-oak/cover-after.jpg) |

*Hem & Oak is a fictional home goods brand. Both versions use the same checkout data.*

<details>
<summary>Compare the other four slides</summary>

In the survey, 68 of 100 shoppers cited delivery cost. The redesigned chart makes the top reason clear even if you cover the numbers.

| Before | After |
| :---: | :---: |
| [![Survey with equal-sized cards for 22, 68 and 10 shoppers](docs/hem-and-oak/survey-before.png)](docs/hem-and-oak/survey-before.png) | [![Ranked chart showing 68 shoppers cited delivery cost, 22 cited account creation and 10 cited payment failure](docs/hem-and-oak/survey-after.jpg)](docs/hem-and-oak/survey-after.jpg) |
| [![Checkout performance spread across a dashboard of cards](docs/hem-and-oak/performance-before.png)](docs/hem-and-oak/performance-before.png) | [![The 59% completion rate beside aligned quarterly figures showing more orders but lower completion](docs/hem-and-oak/performance-after.jpg)](docs/hem-and-oak/performance-after.jpg) |
| [![Cart value table with three separate callouts below it](docs/hem-and-oak/cart-value-before.png)](docs/hem-and-oak/cart-value-before.png) | [![The highlighted row shows a six percentage point drop for carts between $50 and $74.99](docs/hem-and-oak/cart-value-after.jpg)](docs/hem-and-oak/cart-value-after.jpg) |
| [![Two separate checkout panels for a proposed free delivery reminder test](docs/hem-and-oak/proposal-before.png)](docs/hem-and-oak/proposal-before.png) | [![Aligned checkout totals with the new message highlighted, Add $13 for free delivery](docs/hem-and-oak/proposal-after.jpg)](docs/hem-and-oak/proposal-after.jpg) |

</details>

<details>
<summary>See four backgrounds for the same cover</summary>

The skill chooses a background automatically. To explore alternatives, try asking “Show me three other backgrounds for the cover. Keep the text, artwork and layout in place.”

| Original paper | Window light |
| :---: | :---: |
| [![Orange parcel on lightly textured paper](docs/hem-and-oak/cover-after.jpg)](docs/hem-and-oak/cover-after.jpg) | [![Soft window and leaf shadows falling behind the parcel](docs/hem-and-oak/window-light.jpg)](docs/hem-and-oak/window-light.jpg) |
| **Torn kraft** | **Postmark** |
| [![A torn paper edge exposes corrugated cardboard behind the parcel](docs/hem-and-oak/torn-kraft.jpg)](docs/hem-and-oak/torn-kraft.jpg) | [![A faded postal stamp frames the parcel](docs/hem-and-oak/postmark.jpg)](docs/hem-and-oak/postmark.jpg) |

</details>

## Install

Open your project in Codex, Claude Code, Cursor or Google Antigravity. If your agent can run terminal commands, paste this into chat.

```text
Install this skill for my project from GitHub.
https://github.com/erik-ksth/redesign-slides
Check that you can load the skill and its reference files.
```

<details>
<summary>Install from the terminal with npx</summary>

With [Node.js](https://nodejs.org/) and [Git](https://git-scm.com/) installed, run this in your project folder.

```sh
npx skills add erik-ksth/redesign-slides
```

Select your agent and choose **Project**. Choose **Global** to use the skill across projects.

</details>

## Try it

Start a new chat in the same project, attach your slides and paste this prompt.

```text
Use redesign-slides to redesign this deck.
Keep the slide count, numbers and speaker notes.
Save a separate copy.
```

### Example prompts

| Goal | What to ask |
| --- | --- |
| Animate an HTML deck | Redesign review.html in 16:9. Reveal the title one line at a time and keep the arrow keys working. |
| Follow brand guidelines | Refresh this board report. Keep our logo and white background on every slide. |
| Review one slide | Look at the survey slide in report.pptx. What can you tell with the numbers hidden? Leave the file unchanged. |
| Plan a video | Show one design change at a time. Give me a shot list and a narration line for each change. |

## Update

<details>
<summary>Show update commands for project and global installs</summary>

Save any local edits first. If you installed with `npx skills add`, run the command for your installation.

| Installation | Command |
| --- | --- |
| Project | `npx skills update redesign-slides -p` |
| Global | `npx skills update redesign-slides -g` |

To check for updates without installing them, run `npx skills check redesign-slides`. For a manual installation, extract the latest ZIP and replace the skill folder. Download it from [GitHub Releases](https://github.com/erik-ksth/redesign-slides/releases).

</details>
