# Paper Schematics Source Map

This skill is an original workflow distilled from a series of reviewed teaser and method-overview
figures. The projects below informed specific ideas; none is vendored, installed or copied. The PPT
toolkit in `ppt/` is original code; it depends on pptxgenjs (MIT), which `npm ci` installs from
the bundled lockfile into the user's figure folder.

| Source | Pinned commit | Reference paths | Use in this skill | Not adopted |
|---|---:|---|---|---|
| 0xE1337/thesis-figure-skill | `56e154d5735ece826a8d872cd6bb071c84a84a22` | `skills/thesis-figure-skill/SKILL.md`, `references/design-and-review.md` | A contract comment at the top of the figure source (claim, hero, deletion test); one class of defect per review round. | Thesis defaults, CJK/XeLaTeX setup, draw.io output, skeleton library. |
| SipengXie2024/superpower-writing | `b6f6507507001549052a00e33052f555b10b47b7` | `skills/tikz-figures/SKILL.md`, `references/figure-rhetoric.md` | Write the figure's one sentence before drawing; overview stages follow the Method subsections; fresh-context reviewers. | Mandatory density quotas, required legend bars, the full checker suite. |
| dwzhu-pku/PaperBanana | `9ceea039be86dd40294361856a4b7bf097d9e2b7` | `style_guides/neurips2025_diagram_style_guide.md`, `skill/SKILL.md` | Faithfulness is checked again after styling; faithfulness and readability rank above aesthetics. | Raster image generation and the image-model pipeline. |

The integrated planning guide has its own [pinned source and adaptation notes](planning/source-map.md).
