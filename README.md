# E2E Tests for console-table-printer and simple-wcswidth

![Daily Tests](https://github.com/console-table-printer/e2e/workflows/Daily%20Tests/badge.svg)
![Node.js 16 Tests](https://github.com/console-table-printer/e2e/workflows/Node.js%2016%20Tests/badge.svg)

This repository contains end-to-end tests for the [console-table-printer](https://github.com/ayonious/console-table-printer) and [simple-wcswidth](https://github.com/ayonious/simple-wcswidth) packages.

## Test a New Release (manual button)

After publishing a new version of `console-table-printer` or `simple-wcswidth`:

1. Go to **Actions → Update Dependencies → Run workflow** (optionally set a commit message).
2. The workflow sets only those two packages to their latest npm versions, regenerates `yarn.lock`
   and commits straight to `main`. Jest, ts-jest and TypeScript are not touched; Dependabot
   handles those.
3. Pushes made by a workflow do not start other workflows, so then run **Daily Tests** and
   **Node.js 16 Tests** by hand (**Actions → the workflow → Run workflow**) to see whether the new
   release still works.

## Test Types

### JavaScript Tests (Jest)

- **console-table-printer**: Tests for basic and advanced table functionality
- **simple-wcswidth**: Tests for character width calculation with various character sets
- **Types**: Tests for proper exports and type definitions

### TypeScript Tests

- **TypeScript Import Tests**: Verify that both packages can be properly imported in TypeScript
- **Type Checking**: Ensure that exported types are correctly defined and usable

## Running Tests

```bash
# Install dependencies
yarn

# Run all tests
yarn test
```

## Test Structure

```
tests/
├── console-table-printer/   # Tests for console-table-printer
│   ├── basic.test.js        # JavaScript basic tests
│   ├── advanced.test.js     # JavaScript advanced tests
│   ├── types.test.js        # JavaScript type exports tests
│   ├── basic.test.ts        # TypeScript basic tests
│   ├── advanced.test.ts     # TypeScript advanced tests
│   └── types.test.ts        # TypeScript type definitions tests
└── simple-wcswidth/         # Tests for simple-wcswidth
    ├── basic.test.js        # JavaScript basic tests
    ├── advanced.test.js     # JavaScript advanced tests
    ├── types.test.js        # JavaScript type exports tests
    ├── basic.test.ts        # TypeScript basic tests
    ├── advanced.test.ts     # TypeScript advanced tests
    └── types.test.ts        # TypeScript type definitions tests
```

## Automated Testing

This repository uses GitHub Actions to run tests automatically, daily, on push to `main`, on
pull requests and manually:

- `daily-tests.yml` runs the tests on Node.js 18.x, 20.x, 22.x, 24.x and 26.x
- `node16-tests.yml` runs them on Node.js 16.x, with Jest 29 (Jest 30 does not support Node 16)

## Dependency Updates

- Dependabot (`.github/dependabot.yml`) opens weekly PRs for npm packages and GitHub Actions,
  grouping minor and patch updates into one PR.
- `dependabot-weekly-merge.yml` runs every Monday at 06:00 UTC (or manually) and squash-merges
  the Dependabot PRs whose `Daily Tests` and `Node.js 16.x Tests` jobs, and all other checks, are
  green. Major version bumps are skipped and left for manual review.
