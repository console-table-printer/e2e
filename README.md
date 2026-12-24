# 🧪 E2E Tests for console-table-printer

![JS Daily Tests](https://github.com/console-table-printer/e2e/actions/workflows/js-daily-tests.yml/badge.svg)
![JS Node.js 16 Tests](https://github.com/console-table-printer/e2e/actions/workflows/js-node16-tests.yml/badge.svg)
![Python Daily Tests](https://github.com/console-table-printer/e2e/actions/workflows/python-daily-tests.yml/badge.svg)

This repo checks that the published packages really work: it installs them the way a user would and
runs tests against them. There are two independent projects:

- [js/](js/README.md) tests `console-table-printer` and `simple-wcswidth` from npm
- [python/](python/README.md) tests `console-table-printer` from PyPI

## 🕹️ How to Operate

Most of the time you don't have to do anything. All tests run every day at midnight UTC, and also on
every pull request and push to `main`.

The one time you need to step in is after a release. To start a workflow by hand, go to
**Actions → pick the workflow → Run workflow**.

### 📦 I released a new npm version

1. Run **JS Update Dependencies**. It moves `console-table-printer` and `simple-wcswidth` to their
   latest versions and commits straight to `main`, without a PR.
2. Run **JS Daily Tests** and **JS Node.js 16 Tests** to see if the new release works.

Don't skip step 2: the update commit doesn't start the tests by itself, so you would only find out
at the next daily run.

### 🐍 I released a new PyPI version

Just run **Python Daily Tests**. There is nothing to update, because it always installs the latest
version from PyPI.

## 🗺️ What Gets Tested

| Workflow | Runs on |
| --- | --- |
| **JS Daily Tests** | Node.js 18, 20, 22, 24 and 26 |
| **JS Node.js 16 Tests** | Node.js 16, using Jest 29 because Jest 30 doesn't support it |
| **Python Daily Tests** | Python 3.7, 3.9, 3.11, 3.13 and 3.14, on Ubuntu and Windows |

## 💻 Running Tests Locally

JavaScript and TypeScript:

```bash
cd js
yarn
yarn test
```

Python:

```bash
cd python
python3 -m venv .venv
.venv/bin/pip install -U -r requirements.txt
.venv/bin/pytest
```

## 🔄 Dependency Updates

Other dependencies mostly take care of themselves:

- **Every week**, Dependabot opens PRs for the npm packages in `js/` and for GitHub Actions. Minor
  and patch updates are grouped into one PR.
- **Every Monday at 06:00 UTC**, the **Weekly Dependabot Merge** workflow merges the Dependabot PRs
  where all checks are green. You can also run it by hand.
- **Major version bumps** are never merged automatically. Please review those yourself.
