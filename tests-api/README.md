# API Tests — ServeRest

**English** | [Português](README.pt-BR.md)

Tests for the public [serverest.dev](https://serverest.dev) API in Java 17 with REST Assured, JUnit 6 and Allure.

## How to run

CI uses Temurin 17; locally you need JDK 17 or newer. Maven comes through the wrapper.

```bash
./mvnw test              # runs the tests
./mvnw allure:report     # builds evidence/index.html from the last run
```

On Windows, use `mvnw.cmd`. To point at another environment: `BASE_URL=http://localhost:3000 ./mvnw test`.

## Last run

2026-11-16, local: 13 tests, 13 passed with `./mvnw clean test`. The report is in [evidence/index.html](evidence/index.html) (a single file that opens straight in the browser). Every test has its request and response attached.

## What is covered

| Class | Scenario | What I check |
|---|---|---|
| `LoginTest` | valid login | 200, message, `Bearer` token and no extra fields |
| `LoginTest` | wrong password | 401 and the exact body, with no `authorization` |
| `LoginTest` | missing `password` | 400 validation error |
| `UsuariosTest` | list | 200 and `quantidade` equal to the list size |
| `UsuariosTest` | unknown id | 400 `Usuário não encontrado` (ServeRest does not use 404) |
| `UsuariosTest` | create | 201, then a GET returning exactly what was sent |
| `UsuariosTest` | duplicate email | 400 |
| `UsuariosTest` | update | 200 and a GET with the new name |
| `UsuariosTest` | delete | 200 and the GET starts returning 400 |
| `ProdutosTest` | list without token | 200 (public route) |
| `ProdutosTest` | create without token | 401 |
| `ProdutosTest` | create as a regular user | 403 |
| `ProdutosTest` | create as admin | 201 and a GET returning the product that was sent |

## Structure

```
tests-api/
├── pom.xml
├── mvnw, mvnw.cmd, .mvn/          # Maven Wrapper
├── evidence/index.html            # Allure report from the last run
└── src/test/
    ├── java/io/github/felipeabreuti/api/
    │   ├── data/                  # payload records and TestData (test data)
    │   ├── support/               # ApiSpec (shared spec) and Accounts (sign-up/login)
    │   ├── LoginTest.java
    │   ├── UsuariosTest.java
    │   └── ProdutosTest.java
    └── resources/junit-platform.properties   # parallel execution
```

## Why it looks like this

I used REST Assured because it is what shows up most in QA teams working with Java backends, and given/when/then with Hamcrest matchers keeps the contract readable inside the test. Since the E2E suite is already Playwright, I also avoided repeating the same tool in both suites.

The tests talk to a public, shared environment, so every email and product name gets a random suffix with a timestamp. The only fixed data is the `fulano@qa.com` user, which ServeRest itself keeps. When I need an admin, I create one on the spot (`Accounts.newAdminBearerToken()`); no credentials are stored anywhere.

For create, update and delete I don't trust the success message alone: I always do a GET afterwards to see that the change really happened. And I compare the whole body (`body("$", equalTo(...))`) whenever I can, so an extra field, like a token leaking in a 401, also breaks the test.

Input data lives in `data/`; expected messages and status codes stay in the test, next to the assertion, because they are exactly what is being checked.

The tests run in parallel (4 threads). That only works because no test depends on another and the REST Assured setup lives in an immutable `RequestSpecification`, without touching the library's static state.
