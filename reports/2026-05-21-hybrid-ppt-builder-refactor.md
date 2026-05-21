# Formal Report PPT Builder Refactor Report

Date: 2026-05-21

## Goal

Refactor `hybrid-ppt-builder` into `formal-report-ppt-builder`: a customized
academic and industrial formal-report PPT generation skill.

The new design integrates three strengths:

- `Presentations`: workspace discipline, preview-first QA, contact sheets, and delivery gates.
- `imagegen`: background-only asset generation with explicit fallback and save-path discipline.
- editable reconstruction: PNG/PDF/screenshot conversion through background preservation, editable foreground rebuilding, SVG/native fallback, and object-level validation.

## Scope Decision

The skill now targets only:

- academic defense decks;
- research reports;
- engineering reviews;
- industrial project reports.

It explicitly excludes marketing, sales, pitch, event-poster, casual talk, and decorative brand decks.

## Main Changes

### `SKILL.md`

Rewritten as a hard execution contract:

- required pipeline;
- four-mode router;
- four-profile router;
- tool routing across Presentations/imagegen/editable reconstruction;
- background/foreground contract;
- Gate 1 and Gate 2 rules;
- workspace layout;
- deliverables;
- validation gates;
- script map.

### References

Replaced broken Chinese templates with clean UTF-8 files:

- `references/prompting.md`
- `references/sample-prompts.md`
- `references/prompt-templates.md`

Added:

- `references/profiles.md`

### Scripts

Added executable orchestration and QA scripts:

- `build_workspace.py`
- `classify_inputs.py`
- `generate_background_prompt.py`
- `convert_image_slides.py`
- `export_previews.py`
- `make_contact_sheet.py`
- `validate_formal_report.py`
- `cleanup_workspace.py`

Kept and reused:

- `inspect_pptx.py`

## New Pipeline

```text
Intake
-> Route task mode and profile
-> Write claim/proof-object spine
-> Choose background strategy
-> Gate 1 background approval when required
-> Gate 2 visual sample approval when required
-> Build editable PPTX
-> Export previews
-> Make contact sheet
-> Inspect PPTX package
-> Validate QA gates
-> Deliver final PPTX and QA summary
```

## Validation Performed

Completed:

```text
python -m py_compile scripts/*.py
```

Completed:

```text
python scripts/build_workspace.py --task-slug smoke-test --task-mode create-from-brief --profile engineering-review --title "Smoke Test" --json
```

Completed:

```text
python scripts/classify_inputs.py --prompt "把工业项目验收报告做成正式PPT，包含架构和生产数据" --input report.md data.xlsx --json
```

Result:

```json
{
  "task_mode": "manuscript-to-report",
  "profile": "industrial-project-report"
}
```

Completed:

```text
python scripts/make_contact_sheet.py tmp/smoke/previews/slide-01.png --output tmp/smoke/qa/contact-sheet.png
```

Completed:

```text
python scripts/inspect_pptx.py tmp/smoke/sample-formal-report.pptx --expect-slides 1 --min-native-objects 3 --require-native-text
```

Completed:

```text
python scripts/validate_formal_report.py --pptx tmp/smoke/sample-formal-report.pptx --qa-dir tmp/smoke/qa --preview-dir tmp/smoke/previews --contact-sheet tmp/smoke/qa/contact-sheet.png --expect-slides 1 --min-native-objects 3 --required-term KPI
```

Result: `PASS`

Completed:

```text
python C:\Users\Administrator\.codex\skills\.system\skill-creator\scripts\quick_validate.py .
```

Result: `Skill is valid!`

## Remaining Engineering Opportunities

The skill is now orchestrated, but future versions can go further:

- add a first-party editable PPTX builder instead of relying on external deck construction;
- add OCR-assisted reconstruction for PNG/PDF inputs;
- add PowerPoint COM SVG-to-shape conversion checks;
- add layout JSON checks when a renderer can provide element bounding boxes;
- add a richer formal-report scorecard for claim/proof alignment and readability.
