# KnoxLore

The source for [knoxlore.com](https://knoxlore.com): sourced history and lore of Knoxville and East Tennessee. A Python script builds a static site. Cloudflare Pages deploys `site/` from `main`.

**Start with [CLAUDE-HANDOFF.md](CLAUDE-HANDOFF.md)** for the current status and the rules. Changes are logged in [DEVELOPMENT-CHANGELOG.md](DEVELOPMENT-CHANGELOG.md).

## Layout

| Where | What |
|---|---|
| `editorial/` | Everything the site is written from: `topics.tsv` (the catalog), `articles/` (one text file per story), picture records, calendar days, quiz and reading guides |
| `build.py` and the other scripts beside it | The generator. `build.py` runs the rest |
| `site/` | The built site. Do not edit its HTML; edit the sources and rebuild |
| `functions/`, `workers/` | The contact and submission forms ([how they work](docs/SUBMISSION-WORKFLOW.md)) |
| `qa/`, `validate_*.py` | Checks, and a local test server |
| `docs/` | Open work and notes (below) |

## Build and check

```bash
python3 update_dates.py && python3 build.py && python3 export_v11.py
python3 validate_phase1.py && python3 validate_v11.py
python3 qa/seo_audit.py && python3 qa/inventory.py && node qa/test_submit.mjs
```

`node qa/dev_server.mjs` serves the site locally with a fake mail and database service.

## Where the open work is

- `docs/overnight/DEFERRED_TASKS.md`: what was left undone and why
- `docs/overnight/EDITORIAL_NOTES.md`: source conflicts and thin stories
- `docs/overnight/CONTENT_INVENTORY.md`: shortest stories first
- `docs/photo-sourcing-handoff.md`: picture leads
- `docs/overnight/session-notes/`: research and checking notes from December 26
- `docs/history/`: finished reports and old release notes
