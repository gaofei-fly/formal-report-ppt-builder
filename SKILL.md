---
name: "formal-report-ppt-builder"
description: "Build academic and industrial formal-report PowerPoint decks with a strict hybrid workflow: restrained background systems, PowerPoint-native editable foreground content, selective imagegen backgrounds, optional PNG/PDF/screenshot reconstruction, rendered previews, contact sheets, and object-level PPTX validation. Use for thesis defenses, research reports, engineering reviews, industrial project reports, technical training reports, internal technical reviews, and formal manuscript-to-deck work. Do not use for marketing, sales, pitch, event-poster, or decorative brand decks."
---

# Formal Report PPT Builder

Create formal academic and industrial report decks with one default contract:
stable background layers, native editable foreground objects, preview evidence,
and object-level validation before delivery.

## Scope

Use this skill only for:

- academic defense or thesis-style decks;
- research progress, paper, or lab reports;
- engineering design, architecture, or technical review decks;
- industrial project, operation, commissioning, training, or acceptance reports.

Do not optimize for marketing decks, sales decks, pitch decks, event posters,
brand campaigns, casual talks, or decorative template showcases.

## Required Pipeline

Every substantial task follows this state machine:

1. **Intake:** classify inputs and user intent.
2. **Route:** choose one task mode and one formal-report profile.
3. **Content spine:** write slide claims and proof objects.
4. **Visual system:** decide background source and foreground editability.
5. **Gate 1:** approve new background direction when required.
6. **Gate 2:** approve 2-3 visual sample slides when required.
7. **Build:** create the full editable PPTX.
8. **Preview:** export slide PNGs and a contact sheet.
9. **Validate:** inspect PPTX package, native objects, text, media, previews, and QA rules.
10. **Deliver:** final PPTX plus concise QA summary.

If a gate is skipped because the user asked for one-shot/fast/no-confirmation
work, record that in the final QA summary and still run preview/validation.

## Mode Router

Choose exactly one task mode:

- `create-from-brief`: create a new formal report from a brief, outline, or structured bullets.
- `manuscript-to-report`: condense a manuscript, report, article, markdown file, or speech draft.
- `rebuild-from-existing`: rebuild PPT/PDF/PNG/screenshots into editable foreground slides.
- `revise-formal-deck`: edit selected slides while preserving an existing formal report system.

Choose exactly one primary profile:

- `academic-defense`: thesis, dissertation, qualifying exam, or defense presentation.
- `research-report`: lab, paper, grant, experiment, or research progress report.
- `engineering-review`: architecture, design review, algorithm/system review, or technical decision deck.
- `industrial-project-report`: implementation, operation, production, training, acceptance, or project summary.

Use `scripts/classify_inputs.py` for a first-pass routing manifest when inputs
or intent are unclear.

## Tool Routing

- Use **Presentations-style orchestration** for workspace layout, claim spine,
  design system, rendered previews, contact sheets, QA ledger, and cleanup.
- Use **imagegen** only for raster backgrounds or supporting visual assets that
  do not carry slide-specific claims, text, labels, data, or conclusions.
- Use **editable reconstruction** for PNG/PDF/screenshot/flattened slide inputs:
  preserve or reconstruct backgrounds, then rebuild foreground meaning as native
  PowerPoint objects; use SVG only for stable complex graphics.

Do not deliver whole-slide screenshots, flattened foreground images, image-only
tables, or unvalidated SVG layers as the final editable deck unless the user
explicitly accepts low editability.

## Background And Foreground Contract

Background layer:

- may be PNG/JPEG or deterministic drawing;
- provides visual continuity, technical atmosphere, page furniture, and safe zones;
- must not contain required slide-specific claims, labels, dense text, data, or conclusions;
- must not reduce readability of small text, tables, charts, or diagrams.

Foreground layer:

- carries all slide-specific meaning and must be editable by default;
- uses PowerPoint-native text for titles, claims, labels, notes, page markers, and table/chart text;
- uses native shapes for cards, dividers, arrows, timelines, diagrams, and layout containers;
- uses native charts/tables when users may edit values or labels;
- uses SVG only for stable symbols, line art, technical motifs, or complex decorative modules.

## Gate Rules

Gate 1, background approval, is required when:

- imagegen creates or edits a background;
- a reference image is used only as style guidance;
- a new deterministic background becomes deck-wide;
- multiple background directions are plausible.

Gate 2, visual sample approval, is required when:

- a new deck-wide visual system is created;
- typography, density, or foreground grammar materially changes;
- manuscript-to-report work needs readability calibration.

Gate 2 sample slides should include:

- one cover/title slide;
- one dense content, table, or chart slide;
- one process, diagram, or comparison slide when relevant.

## Workspace And Deliverables

Prefer thread-scoped workspaces:

```text
outputs/<CODEX_THREAD_ID-or-manual-id>/formal-report-ppt-builder/<task-slug>/
  input/
  assets/
  backgrounds/
  slides/
  previews/
  qa/
  output/
```

Use `scripts/build_workspace.py` to create the structure and manifest.

Final deliverables:

- `output/<descriptive-title>.pptx`;
- preview PNGs under `previews/`;
- contact sheet under `qa/contact-sheet.png`;
- `qa/qa-report.json`;
- concise final QA summary.

Scratch files stay inside the workspace. If the user provides an external
output directory, copy only final deliverables there.

## Validation Gates

Before delivery:

- export preview PNGs with PowerPoint COM if available, LibreOffice if available, or clearly report package-only fallback;
- generate a contact sheet from previews;
- run `scripts/inspect_pptx.py`;
- run `scripts/validate_formal_report.py`;
- verify expected slide count, 16:9 size, native text, native foreground object counts, media counts, and required terms;
- verify Chinese text is not garbled in native text and preview renders;
- verify the deck is not just a background plus one foreground image per slide;
- record accepted limitations in `qa/qa-report.json`.

Package inspection is not a substitute for visual preview. If real preview
export is unavailable, state that manual PowerPoint preview remains required.

## References

- `references/prompting.md`: formal report content, style, and editability rules.
- `references/profiles.md`: four supported formal-report profiles and QA gates.
- `references/sample-prompts.md`: clean Chinese reusable prompts.
- `references/prompt-templates.md`: compatibility pointer to current prompt templates.

## Scripts

- `scripts/build_workspace.py`: create thread-scoped workspace and manifest.
- `scripts/classify_inputs.py`: classify task mode, profile, and input roles.
- `scripts/generate_background_prompt.py`: create background-only imagegen prompts.
- `scripts/convert_image_slides.py`: delegate PNG slide reconstruction to the editable reconstruction converter.
- `scripts/export_previews.py`: export slide previews via PowerPoint COM or LibreOffice.
- `scripts/make_contact_sheet.py`: create preview contact sheets.
- `scripts/inspect_pptx.py`: inspect PPTX native object and media evidence.
- `scripts/validate_formal_report.py`: write QA report and enforce formal-report gates.
- `scripts/cleanup_workspace.py`: remove scratch files safely after delivery.
