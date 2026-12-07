# Key Interview Topics Checklist (Python + Playwright + Pytest)

## A. Python Core (For Automation)
- [ ] OOP in Framework: Inheritance (`BasePage` -> `LoginPage`), Encapsulation (private locators), Abstraction
- [ ] Decorators & Generators (`@pytest.fixture` with `yield` for setup/teardown)
- [ ] `*args` & `**kwargs` (passing flexible params to API wrappers / Playwright helpers)
- [ ] Context Managers (`with sync_playwright() as p:`)
- [ ] Exception handling (`try/except/finally`, custom assertions, Playwright `TimeoutError`)
- [ ] Working with JSON (`json.load`, `json.dumps`), `.env` (`os.getenv`), and `pathlib`

## B. Playwright (UI + API)
- [ ] Architecture: Browser -> BrowserContext (isolated incognito session) -> Page (tab)
- [ ] Sync vs Async Playwright (`sync_playwright` vs `async_playwright`)
- [ ] Auto-waiting & Actionability checks (visible, stable, enabled, receives events)
- [ ] Recommended Locators: `get_by_role`, `get_by_text`, `get_by_label`, `get_by_test_id`, CSS, XPath
- [ ] Web-first Assertions: `expect(locator).to_be_visible()`, `to_have_text()`, `to_have_url()`
- [ ] Handling Frames (`frame_locator`), Alerts/Dialogs (`page.on("dialog")`), Multiple Tabs (`expect_page`)
- [ ] Network Interception / Mocking (`page.route`) & API testing via `playwright.request.new_context()`
- [ ] Storage State (`context.storage_state(path="auth.json")`) to skip repeated UI login
- [ ] Debugging: `PWDEBUG=1`, Playwright Inspector, Trace Viewer (`tracing.start/stop`)

## C. API Automation
- [ ] HTTP Methods: `GET`, `POST`, `PUT`, `PATCH`, `DELETE` (idempotency & safety)
- [ ] Status Codes: `200`, `201`, `204`, `400`, `401`, `403`, `404`, `422`, `500`, `502/503`
- [ ] Headers, Query Params vs Path Params, Request Body (JSON vs Form Data)
- [ ] Authentication: Bearer Token (JWT), Session Cookies, API Keys, Basic Auth
- [ ] Validations: Status code, Response time, Response headers, JSON body values, JSON Schema validation
- [ ] API Chaining: Extract `token` or `order_id` from Response 1 and pass to Request 2

## D. Pytest Framework Mastery
- [ ] Fixture Scopes: `function` (default), `class`, `module`, `package`, `session`
- [ ] `yield` fixtures for setup + teardown
- [ ] `conftest.py` hierarchy & sharing fixtures across test directories
- [ ] `@pytest.mark.parametrize` for Data-Driven Testing
- [ ] Custom Markers (`-m "smoke and not slow"`) registered in `pytest.ini`
- [ ] Pytest Hooks (`pytest_runtest_makereport` for screenshot on failure)
- [ ] Parallel Execution (`pytest -n auto` using `pytest-xdist`) & Retries (`pytest-rerunfailures`)
- [ ] Reporting (`pytest-html` / `allure-pytest`)
