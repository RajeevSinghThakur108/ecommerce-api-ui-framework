# Hybrid API + UI Automation Framework Architecture

## 1. Overview (Big Picture)
This framework is designed as a **Hybrid Test Automation Framework** using **Python + Pytest + Playwright** for an E-Commerce application covering:
- **User Login** (UI & API)
- **Product Search** (UI & API)
- **Add to Cart** (UI & API)
- **Checkout** (UI & API)
- **Order Receipt Verification** (UI & API)

Playwright gives us **one unified tool** for both **Browser UI Automation** (`Page` / `BrowserContext`) and **API Automation** (`APIRequestContext` / `requests`), making hybrid E2E testing fast, reliable, and interview-ready.

---

## 2. Folder Structure & Responsibilities

```text
ecommerce-api-ui-framework/
├── MD/                          # All documentation, rules, goals, topics & interview Q&A
│   ├── architecture.md
│   ├── rules.md
│   ├── goal.md
│   ├── topics.md
│   └── interview_qa.md
├── config/                      # Environment & URL configuration management
│   └── config_reader.py
├── api/                         # API Client Layer (Service Object Model)
│   ├── base_api_client.py       # Common HTTP wrapper (GET, POST, PUT, DELETE, headers, auth)
│   ├── auth_api.py              # Login / token generation endpoints
│   ├── product_api.py           # Product list & search endpoints
│   └── order_api.py             # Cart, checkout & order receipt endpoints
├── pages/                       # UI Layer (Page Object Model - POM)
│   ├── base_page.py             # Reusable Playwright wrappers (click, fill, wait, screenshot)
│   ├── login_page.py            # Login page locators & actions
│   ├── product_page.py          # Search & product listing actions
│   ├── cart_page.py             # Cart verification & checkout trigger
│   └── checkout_page.py         # Shipping, payment, order placement & receipt extraction
├── utils/                       # Shared helpers (Logging, JSON/Data loader, Custom assertions)
│   ├── logger.py
│   ├── data_loader.py
│   └── assertions.py
├── test_data/                   # External test data (JSON files)
│   └── ecommerce_data.json
├── tests/                       # Pytest test suite separated by test layer
│   ├── conftest.py              # Pytest fixtures (browser, page, api_context, auth token, hooks)
│   ├── api/                     # Fast API-only tests
│   ├── ui/                      # UI-only POM tests
│   └── e2e/                     # Hybrid API + UI End-to-End tests
├── reports/                     # HTML / Allure reports & failure screenshots
├── logs/                        # Execution logs
├── pytest.ini                   # Pytest markers, testpaths, CLI defaults
└── requirements.txt             # Python dependencies
```

---

## 3. Design Patterns Used (Interview Highlights!)

1. **Page Object Model (POM)** (`pages/`):
   - Separates UI locators & page interactions from test assertions.
   - Every page inherits from `BasePage` to avoid repeating Playwright boilerplate.
2. **Service Object / API Client Pattern** (`api/`):
   - Mirrors POM for APIs. Each domain (`auth_api`, `product_api`, `order_api`) wraps endpoints cleanly.
   - `BaseApiClient` handles base URL, headers, auth tokens, and logging in one place.
3. **Fixture-Driven Dependency Injection** (`tests/conftest.py`):
   - Pytest fixtures manage browser lifecycle, API request context, authenticated sessions, and teardown/screenshots on failure.
4. **Data-Driven Testing (DDT)** (`test_data/` + `@pytest.mark.parametrize`):
   - Keeps credentials, search queries, and shipping details outside test code.
5. **Hybrid API + UI Testing** (`tests/e2e/`):
   - Instead of doing slow UI login before every checkout test, use API to log in / seed cart state, open UI directly at checkout, and verify the final order receipt via both UI & API!

---

## 4. Execution Flow Diagram

```text
[pytest command / markers]
        │
        ▼
[tests/conftest.py] ──► Loads config & test_data ──► Creates api_context & page fixtures
        │
        ├──► tests/api/  ──► Calls api/*_api.py ──► BaseApiClient ──► Asserts status & JSON
        │
        ├──► tests/ui/   ──► Calls pages/*_page.py ──► BasePage (Playwright) ──► Asserts UI state
        │
        └──► tests/e2e/  ──► API Setup (Auth/Seed) ──► UI Flow (Cart/Checkout) ──► API Receipt Check
```

---

## 5. Practice Target Application Suggestion
- **Primary (Recommended for Hybrid UI + API):** `https://automationexercise.com` (has both real E-Commerce UI and documented REST APIs at `/api/productsList`, `/api/searchProduct`, `/api/verifyLogin`, etc.)
- **Alternative (UI-focused quick practice):** `https://www.saucedemo.com` (clean login -> add to cart -> checkout -> order receipt UI flow).
