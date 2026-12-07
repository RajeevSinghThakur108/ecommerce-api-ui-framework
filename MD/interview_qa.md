# Interview Questions & Answers (Python + Playwright + Pytest + API & UI)

## 1. Framework & Architecture

**Q1. Explain your Automation Framework architecture.**
- **Answer:** I built a **Hybrid API + UI Automation Framework** using **Python, Pytest, and Playwright** following **Page Object Model (POM)** for UI and **Service Object / API Client Pattern** for APIs.
  - `pages/` holds UI locators and page actions inheriting from `BasePage`.
  - `api/` holds API endpoint classes inheriting from `BaseApiClient`.
  - `tests/` is split into `api/`, `ui/`, and `e2e/` with shared fixtures in `conftest.py`.
  - `config/` and `test_data/` externalize environments and payloads, while `utils/` handles logging, data loading, and reusable assertions.

**Q2. Why did you combine API and UI in one framework?**
- **Answer:** Pure UI tests are slow and brittle for test data setup. With a hybrid approach:
  1. We test backend contracts fast at the API layer (`tests/api/`).
  2. In E2E tests (`tests/e2e/`), we use APIs for **pre-condition setup** (e.g., user login/token or seeding cart data) and **post-condition verification** (verifying the order receipt in backend after UI checkout), keeping E2E runs fast and reliable.

---

## 2. Playwright Specifics

**Q3. How is Playwright faster and more reliable than Selenium?**
- **Answer:**
  1. **WebSocket Architecture:** Playwright communicates over a persistent WebSocket connection (bi-directional) instead of HTTP-per-command (WebDriver), avoiding network round-trip overhead.
  2. **Auto-waiting:** Before clicking or typing, Playwright automatically checks that an element is attached, visible, stable, enabled, and unobscured — drastically reducing flaky tests and eliminating `time.sleep()`.
  3. **BrowserContext:** One browser instance can spawn multiple isolated incognito-like `BrowserContext`s in milliseconds, enabling clean parallel test isolation.

**Q4. What is the difference between `Browser`, `BrowserContext`, and `Page`?**
- **Answer:**
  - `Browser`: The browser process itself (Chromium, Firefox, WebKit) — heavy to launch, usually `session`-scoped.
  - `BrowserContext`: An isolated incognito-like session with separate cookies, localStorage, and cache — cheap to create, usually `function`-scoped for test isolation.
  - `Page`: A single tab/window inside a `BrowserContext`.

**Q5. How do you avoid logging in through UI before every single test?**
- **Answer:** Two ways in Playwright:
  1. **Storage State:** Log in once in a fixture, save cookies/localStorage via `context.storage_state(path="auth.json")`, and load `storage_state="auth.json"` in new contexts.
  2. **API Login Injection:** Call the login API, capture the auth token/cookies, and inject them into the `BrowserContext` before navigating to the protected page.

**Q6. What are web-first assertions in Playwright?**
- **Answer:** Assertions like `expect(locator).to_be_visible()` or `expect(locator).to_have_text("Order Confirmed")` automatically retry until the condition becomes true or timeout expires, unlike Python's plain `assert` which evaluates only once immediately.

**Q7. How do you debug a failing Playwright test?**
- **Answer:**
  1. Capture **Screenshots** on failure via `pytest_runtest_makereport` hook.
  2. Use **Playwright Trace Viewer** (`context.tracing.start(screenshots=True, snapshots=True)`) to inspect DOM snapshots, console logs, and network calls step by step.
  3. Run with `PWDEBUG=1` or `page.pause()` to open the Playwright Inspector.

---

## 3. Pytest Specifics

**Q8. Explain Pytest fixture scopes and `yield`.**
- **Answer:** Scopes control how often a fixture runs: `function` (every test), `class`, `module`, `package`, and `session` (once per test run). Code before `yield` acts as **Setup**, and code after `yield` runs as **Teardown** even if the test fails.

**Q9. How do you capture a screenshot only when a test fails in Pytest?**
- **Answer:** By implementing the `pytest_runtest_makereport` hook wrapper (`@pytest.hookimpl(tryfirst=True, hookwrapper=True)`) in `conftest.py`. It attaches the test phase result (`rep_call`) to `request.node`, and inside the `page` fixture teardown (after `yield`), we check `if request.node.rep_call.failed:` and call `page.screenshot(...)`.

**Q10. How do you run tests in parallel in Pytest?**
- **Answer:** Using `pytest-xdist` with `pytest -n auto` (or `-n 4`). To keep parallel tests safe, each test must use isolated data and a fresh `BrowserContext` (never share mutable global state).

---

## 4. API Automation Specifics

**Q11. How do you handle API chaining (e.g., Login -> Add to Cart -> Order Receipt)?**
- **Answer:** Extract dynamic values (like `token`, `product_id`, or `order_id`) from one API response's JSON (`response.json()["token"]`) and pass them in headers/payload of the next API call, or store them in a fixture / test context.

**Q12. What do you validate in an API test besides status code?**
- **Answer:**
  1. HTTP Status Code (`200`, `201`, `400`, `401`, `404`).
  2. Response Headers (`Content-Type: application/json`).
  3. JSON Body fields & business values (e.g., `order_status == "CONFIRMED"`, `total_amount == price * qty`).
  4. Response Schema / data types (e.g., `order_id` is string/int, `items` is a list).
  5. Negative scenarios (missing fields, invalid token, wrong HTTP method, invalid product ID).

**Q13. Difference between `401 Unauthorized` and `403 Forbidden`?**
- **Answer:** `401` means the client is **not authenticated** (missing or invalid token/credentials). `403` means the client **is authenticated**, but does **not have permission/role** to access that resource.

**Q14. Difference between `PUT` and `PATCH`?**
- **Answer:** `PUT` replaces the entire resource (all fields required; idempotent). `PATCH` performs a partial update on only the fields sent in the payload.

**Q15. What is the purpose of `pytest.ini` in a Pytest framework?**
- **Answer:** `pytest.ini` is the central configuration file at the project root. It defines `testpaths` (where Pytest searches for tests), `addopts` (default CLI flags like `-v`, `--strict-markers`, `--html=...`), and registers custom `markers` (`api`, `ui`, `e2e`, `smoke`) so suites can be filtered cleanly (`pytest -m smoke`) without unknown-marker errors. (See [pytest_ini_guide.md](pytest_ini_guide.md) for full revision notes.)
