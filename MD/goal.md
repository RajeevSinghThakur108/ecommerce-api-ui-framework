# Interview Preparation Goals

## Primary Goal
By tomorrow's interview, you should be able to **confidently design, code, debug, and explain** an end-to-end **Hybrid API + UI Automation Framework** in **Python, Playwright, and Pytest** from scratch.

---

## Target E-Commerce Scenarios to Automate

| # | Flow | API Coverage | UI Coverage |
|---|------|--------------|-------------|
| 1 | **User Login** | Verify `POST` login returns `200`, valid token/session; invalid creds return `401`/`404` | Fill email & password, submit, verify logged-in username or error banner |
| 2 | **Search Product** | `GET`/`POST` search endpoint returns matching products & non-empty JSON list | Search in search bar, validate product cards match search keyword |
| 3 | **Add to Cart** | Add product via API / verify cart payload & quantity | Click "Add to Cart", handle modal/badge count, verify item in Cart page |
| 4 | **Checkout** | Submit order / validate shipping & payment payload | Fill shipping/payment details on Checkout page and click Place Order |
| 5 | **Order Receipt** | Verify order ID, total amount, and status via API response | Verify "Order Confirmed" banner, order ID, and receipt summary on UI |

---

## Milestones (Tonight's Roadmap)

1. **Milestone 1 — Environment & Config Setup (`requirements.txt`, `pytest.ini`, `config/`)**
   - Install dependencies, configure Playwright browsers, load base URLs & credentials.
2. **Milestone 2 — API Layer (`api/` + `tests/api/`)**
   - Implement `BaseApiClient` and endpoint classes; write & run API tests for Login, Search, Cart/Order.
3. **Milestone 3 — UI Page Object Layer (`pages/` + `tests/ui/`)**
   - Implement `BasePage` and E-Commerce POM classes; write & run UI tests with auto-waiting & assertions.
4. **Milestone 4 — Pytest Fixtures & Hooks (`conftest.py`, `utils/`)**
   - Add session/function fixtures, parametrized data loading, logging, and screenshot-on-failure hook.
5. **Milestone 5 — Hybrid E2E Test & Mock Interview Revision (`tests/e2e/` + `MD/interview_qa.md`)**
   - Combine API + UI in one E2E test and practice explaining architecture decisions out loud.
