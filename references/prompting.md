# Prompting And Construction Guidance

Use this reference for formal academic and industrial report decks.

## Working Spec

Write a compact spec before building:

```text
Task mode:
Formal profile:
Input roles:
Audience and setting:
Primary message:
Slide count or target range:
Background strategy:
Foreground editability contract:
Gate strategy:
Output path:
Validation plan:
Constraints:
```

## Content Rules

- Preserve source terminology, evidence, and conclusions.
- Do not invent metrics, organizations, citations, or experimental results.
- Convert prose into claims, short bullets, tables, diagrams, timelines, or chart explanations.
- Keep slide body text readable; move dense support into speaker notes when useful.
- Every core slide should have one claim and one proof object.
- A proof object can be a chart, table, process diagram, comparison, architecture map, experiment setup, or evidence summary.

## Formal Report Style

Default visual direction:

- light canvas;
- blue, blue-gray, charcoal, or restrained technical accents;
- consistent header/footer/page markers;
- clean title, body, chart, and table zones;
- modest line weights and low visual noise;
- practical typography over decorative display type.

Avoid:

- marketing hero layouts;
- event poster composition;
- oversized decorative cards;
- heavy shadows, glossy gradients, and busy backgrounds;
- one-note palettes;
- full-slide AI art carrying foreground meaning.

## Editability Invariants

Repeat these invariants during generation and QA:

- Titles, claims, bullets, labels, page numbers, table text, chart labels, and conclusions must be native PowerPoint text.
- Cards, dividers, arrows, timelines, lanes, and diagram containers must be native PowerPoint shapes when they define meaning.
- Data charts and tables should be native when users may edit values or labels.
- SVG is acceptable for stable symbols, line art, equipment motifs, or complex decorative modules.
- Required slide-specific logic must not be embedded only in the background image or a flattened foreground image.

## imagegen Background Prompt

Use imagegen only for background or non-logical support assets. A good prompt is background-only:

```text
Use case: productivity-visual
Asset type: 16:9 academic or industrial formal report PPT background
Primary request: create a restrained technical report background
Scene/backdrop: light canvas with subtle domain cues, clean title/body/table/chart zones, and stable page furniture
Composition/framing: 16:9 slide background, strongest detail near edges/header/footer, quiet center reading area
Style/medium: polished formal report background, not marketing, not poster-like
Constraints: no slide-specific claims, no dense text, no labels, no logos unless provided, no watermark
Avoid: busy body zones, heavy shadows, saturated gradients, foreground-like diagrams, fake charts, decorative clutter
```

Run Gate 1 before using a new generated background across a full deck unless
the user explicitly skipped confirmations.

## Chinese Deck Handling

- Prefer `Microsoft YaHei` for Chinese when available.
- Keep Chinese titles compact and body bullets short.
- Check preview exports for garbled text, overlap, cramped line spacing, and unreadable small type.
- Do not mix many Chinese font families.
- Treat broken encoding in source text as a blocker; ask for a clean source or repair encoding before building.

## QA Language

Final QA should state:

- task mode and profile;
- gate usage or reason skipped;
- native foreground evidence;
- preview/contact-sheet status;
- known fallback limitations;
- remaining manual review points.
