# Anthropic sources reviewed for animation-craft 1.1

Read on 21 Dec 2026. Nothing is copied: section 13 of SKILL.md restates what was useful in our own words and
numbers. The Weird But True style skill wins every conflict.

## The Explore gallery (claude.ai/explore)

Explore is Anthropic's public gallery of artifacts (small apps, dashboards, pages) picked by Anthropic staff and a few
invited creators, which anyone can open and remix. The listings load from a host this cloud workspace cannot reach,
and no browser of the owner's was connected, so the individual gallery entries were not read this time. Press about
the launch names no animation, video or thumbnail artifacts. To review them: open Explore in a browser, and paste the
links of any entry that looks relevant into the project; each can be read and remixed from there.

## Anthropic's public skills (github.com/anthropics/skills, Apache 2.0 for the example skills)

| Skill | What it does | Taken for us |
|---|---|---|
| canvas-design | Posters and art as PNG/PDF from a written design philosophy, then a refining second pass | Concept-before-drawing, nothing overlaps, margins, subtract-don't-add pass (13.1) |
| frontend-design | Distinct visual design: plan tokens, review the plan against generic defaults, build, critique with screenshots | Default check, one bold element, critique at the sizes people see (13.1) |
| algorithmic-art | Seeded p5.js generative art with parameter controls and seed navigation | Seeded `params` and a seed contact sheet for procedural dressing (13.2) |
| slack-gif-creator | Animated GIFs with a frame builder, easing functions and validators against size limits | Validate deliverables with a script before they go out; review GIFs (13.3, 13.4) |
| webapp-testing | Playwright against local web apps: wait for the page to be ready, capture console errors | Already done by `test-scene/render_test.mjs` (waits for `window.ready`, logs page errors) |
| skill-creator | Writing, testing and tuning skills with eval prompts | Not used yet; a possible next step is a few eval prompts for the two WBT skills |
| theme-factory, brand-guidelines | Preset themes; Anthropic's own brand | Not used: our palettes are pinned in the style skill |
| docx, pptx, xlsx, pdf, doc-coauthoring, internal-comms, mcp-builder, claude-api | Office files, writing, building tools | Not relevant to the visuals |

## Anthropic creative tools

| Tool | What it is | How we use it |
|---|---|---|
| Blender connector (April 2026) | Claude drives Blender's Python API through the BlenderMCP add-on; Blender 4.2+, Claude Desktop or Claude Code on the same machine | Scene inspection, density counts, cleanup, blocking keys on the laptop (13.5) |
| Claude Design | Design canvases in Claude; animations download as MP4 | Owner review of thumbnail concepts side by side (13.1 step 7) |
| Claude Motion | Code-based animation in artifacts, exports MP4; beta on Team and Enterprise plans only | Not used: our engines already render MP4, and it is limited to those plans |
| Adobe, Affinity, Splice connectors | Photoshop/Premiere tools, batch image edits, royalty-free samples | Not set up; Splice could feed the SFX library if its licence fits the asset register |

Sources: anthropic.com/news/claude-for-creative-work; academy.claude.com/tutorials/using-the-blender-connector-in-claude;
support.google.com/youtube/answer/72431 (thumbnail limits); github.com/anthropics/skills.
