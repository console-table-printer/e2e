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

`.github/workflows/daily-tests.yml` runs the tests daily, on push to `main` and manually, on
Python 3.7–3.14 on Ubuntu and Windows.
