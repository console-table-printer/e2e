# E2E Tests for console-table-printer (Python)

![Daily Tests](https://github.com/console-table-printer/e2e-python/workflows/Daily%20Tests/badge.svg)

End-to-end tests for the released [console-table-printer](https://pypi.org/project/console-table-printer/)
package: they install it from PyPI, not from source.

## Running Tests

```bash
python3 -m venv .venv
.venv/bin/pip install -U -r requirements.txt
.venv/bin/pytest
```

## Automated Testing

`.github/workflows/daily-tests.yml` runs the tests daily, on push to `main`, on pull requests
and manually, on Python 3.7–3.14 on Ubuntu and Windows.

## Dependency Updates

- `requirements.txt` is unpinned on purpose, so every run tests the latest PyPI release.
- Dependabot (`.github/dependabot.yml`) opens weekly PRs for GitHub Actions only, grouping minor
  and patch updates into one PR.
- `dependabot-weekly-merge.yml` runs every Monday at 06:00 UTC (or manually) and squash-merges
  the Dependabot PRs whose `Daily Tests` jobs, and all other checks, are green. Major version
  bumps are skipped and left for manual review.
