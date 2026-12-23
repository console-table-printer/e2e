# E2E Tests for console-table-printer

![JS Daily Tests](https://github.com/console-table-printer/e2e/actions/workflows/js-daily-tests.yml/badge.svg)
![JS Node.js 16 Tests](https://github.com/console-table-printer/e2e/actions/workflows/js-node16-tests.yml/badge.svg)
![Python Daily Tests](https://github.com/console-table-printer/e2e/actions/workflows/python-daily-tests.yml/badge.svg)

End-to-end tests for the released packages, as two independent projects:

- [js/](js/README.md): `console-table-printer` and `simple-wcswidth` from npm
- [python/](python/README.md): `console-table-printer` from PyPI

## Dependency Updates

- Dependabot (`.github/dependabot.yml`) opens weekly PRs for the npm packages in `js/` and for
  GitHub Actions, grouping minor and patch updates into one PR.
- `dependabot-weekly-merge.yml` runs every Monday at 06:00 UTC (or manually) and squash-merges
  the Dependabot PRs whose `Daily Tests` (JS and Python) and `Node.js 16.x Tests` jobs, and all
  other checks, are green. Major version bumps are skipped and left for manual review.
