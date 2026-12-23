# E2E Tests for console-table-printer (Python)

![Python Daily Tests](https://github.com/console-table-printer/e2e/actions/workflows/python-daily-tests.yml/badge.svg)

End-to-end tests for the released [console-table-printer](https://pypi.org/project/console-table-printer/)
package: they install it from PyPI, not from source.

## Running Tests

```bash
cd python
python3 -m venv .venv
.venv/bin/pip install -U -r requirements.txt
.venv/bin/pytest
```

## Automated Testing

`.github/workflows/python-daily-tests.yml` runs the tests daily, on push to `main`, on pull requests
and manually, on Python 3.7–3.14 on Ubuntu and Windows.

`requirements.txt` is unpinned on purpose, so every run tests the latest PyPI release.
