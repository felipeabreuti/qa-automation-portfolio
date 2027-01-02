# tests-app

**English** | [Português](README.pt-BR.md)

Mobile tests with Appium and pytest on the [Swag Labs Mobile Sample App](https://github.com/saucelabs/sample-app-mobile) (Android), running on [BrowserStack App Automate](https://www.browserstack.com/app-automate).

## Running

You need Python 3.12 and a BrowserStack account with the APK uploaded (App Management → Upload). The APK comes from the [sample-app-mobile releases](https://github.com/saucelabs/sample-app-mobile/releases) and is not kept in the repository.

Copy `.env.example` to `.env` and fill in:

| Variable | What it is |
|---|---|
| `BROWSERSTACK_USERNAME` | account user name |
| `BROWSERSTACK_ACCESS_KEY` | account access key |
| `BROWSERSTACK_APP_URL` | the `bs://...` returned by the upload |

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

If a variable is missing, the suite stops before opening a BrowserStack session.

## Tests

| Test | What it checks |
|---|---|
| `test_login_valid_user_reaches_catalog` | `standard_user` reaches the `PRODUCTS` screen |
| `test_login_locked_out_user_shows_error` | `locked_out_user` sees the exact lockout message and stays on the login screen |
| `test_checkout_form_submission_completes_order` | cart badge, item in the cart, form, summary and final screen with `THANK YOU FOR YOU ORDER` |

"YOU ORDER" is the app's own text.

## Result

Last run (2026-11-16): 3 tests, 3 passed, on a Google Pixel 8 with Android 14.

- [report.html](evidence/report.html), with the step log, a screenshot of the final screen and the link to the BrowserStack session (device video and logs)

## Notes

- At the end of each test the conftest sends `passed` or `failed` to BrowserStack. Without it every session shows up as "Unmarked" on the dashboard.
- Each step log also goes as an `annotate` to the session timeline, so the steps show up in the report and in the video.
- One driver per test, one at a time. The BrowserStack free plan only allows one session at once.
- Screens only return state, and the `assert` stays in the test.
- Locators use the accessibility id (`test-<text>`). FINISH sits at the end of a list, so I use `UiScrollable` to reach it.
- In CI the job runs on pull requests from this repository or on demand. Pull requests from forks don't get the secrets.
- CI uploads the APK from release 2.7.1 to BrowserStack on every run, because BrowserStack deletes apps uploaded more than 30 days ago. So CI only needs the `BROWSERSTACK_USERNAME` and `BROWSERSTACK_ACCESS_KEY` secrets; `BROWSERSTACK_APP_URL` is still used for local runs.
