# E2E Tests — SauceDemo

**English** | [Português](README.pt-BR.md)

Web tests for [SauceDemo](https://www.saucedemo.com) with Playwright + TypeScript, on Chromium.

## Prerequisites

Node.js 24, the same version used in CI. Playwright needs Node.js 20 or newer.

## Running

```bash
cd tests-e2e
npm ci
npx playwright install chromium
npm test
```

To watch the browser: `npm run test:headed`. To open the report: `npm run test:report`.

## Last run

2026-11-16, local: 8 tests, 8 passed. The report is in [evidence/](evidence/index.html), with a screenshot of the final screen of every test. When a test fails, the full trace also goes into the report.

## What is covered

| Spec | Scenario | What I check |
|---|---|---|
| `login.spec.ts` | `standard_user` | URL `/inventory.html` and title `Products` |
| `login.spec.ts` | `performance_glitch_user` | reaches the inventory despite the slow login (~5s); the measured time goes into the report as an annotation |
| `login.spec.ts` | `locked_out_user` | exact lockout message and stays on the login screen |
| `login.spec.ts` | wrong password | exact message and stays on the login screen |
| `checkout.spec.ts` | cart → form | URL, title and form fields |
| `checkout.spec.ts` | form without first name | `Error: First Name is required` and does not leave step 1 |
| `checkout.spec.ts` | full purchase | summary with 1 item and `Item total: $29.99`, then `Thank you for your order!` |
| `checkout.spec.ts` | full purchase with `performance_glitch_user` | the same flow, with the app running slow |

The checkout tests start from a cart with 1 item (badge and cart checked in `beforeEach`).

## Structure

```
tests-e2e/
├── playwright.config.ts
├── evidence/                # HTML report from the last run
├── src/
│   ├── data/                # users and form data
│   ├── fixtures/            # hands ready Page Objects to each test
│   ├── locators/            # selectors only, one file per page
│   └── pages/               # LoginPage, InventoryPage, CartPage, CheckoutPage
└── tests/
    ├── login.spec.ts
    └── checkout.spec.ts
```

## Why it looks like this

I split selectors, pages and tests into three folders. When SauceDemo changes an id, I change one file in `locators/` and no test. The Page Objects reach the tests through a fixture, each one in its own `BrowserContext`, so the suite runs with `fullyParallel` without one test getting in another's way.

`performance_glitch_user` was picked on purpose: its login takes about 5 seconds. That test exists to prove the suite does not depend on `waitForTimeout` or sleeps. Playwright's auto-wait holds the wait, with the `expect` limit (10s) set in a single place.

For error messages I compare the exact text, not just whether the element is visible. A generic error in place of the expected one has to break the test.

I keep traces only for failures (`retain-on-failure`). With traces on every test the report went over 6 MB and changed on every run, which makes no sense for something under version control. Screenshots stay on for every test.
