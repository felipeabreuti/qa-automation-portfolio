# QA Automation Portfolio

**English** | [Português](README.pt-BR.md)

Test automation for API, web, mobile and load.

| Suite | Tool | Target | Last run | Evidence |
|---|---|---|---|---|
| [tests-api](tests-api/README.md) | Java + REST Assured + Allure | ServeRest | 2026-11-16 · 13 passed | [evidence](tests-api/evidence/) |
| [tests-e2e](tests-e2e/README.md) | Playwright + TypeScript | SauceDemo | 2026-11-16 · 8 passed | [evidence](tests-e2e/evidence/) |
| [tests-app](tests-app/README.md) | Appium + Python (BrowserStack) | Swag Labs Android | 2026-11-16 · 3 passed | [evidence](tests-app/evidence/) |
| [tests-load](tests-load/README.md) | k6 | QuickPizza | 2026-11-16 · smoke passed; last valid full run 2026-10-06 | [evidence](tests-load/evidence/) |

GitHub Actions runs API, E2E and the load smoke test on every push and pull request. The mobile suite runs on demand or on pull requests from this repository, and the full load test is manual ([workflow](.github/workflows/tests.yml)).
