# SauceDemo QA Automation Framework

An automated test suite for [saucedemo.com](https://www.saucedemo.com), built with **Python + Playwright + Pytest**, using the **Page Object Model (POM)** design pattern.

This project demonstrates: end-to-end UI test automation, structured framework design, both positive and negative test scenarios, and CI/CD integration via GitHub Actions.

## What's tested

- **Login** — valid login, invalid password, locked-out user, empty username, empty password
- **Cart** — adding single/multiple items, removing items, sorting by price and name
- **Checkout** — full checkout flow, missing first name validation, missing postal code validation

13 automated test cases total.

## Tech stack

- Python 3.11
- Playwright (browser automation)
- Pytest (test runner)
- GitHub Actions (CI/CD — tests run automatically on every push)

## Project structure

```
saucedemo-qa-portfolio/
├── tests/              # Test files (one per feature area)
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
├── pages/              # Page Object Model classes
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
├── conftest.py          # Shared pytest fixtures
├── .github/workflows/   # CI pipeline config
└── requirements.txt
```

## How to run locally

```bash
git clone <your-repo-url>
cd saucedemo-qa-portfolio
pip install -r requirements.txt
playwright install chromium
pytest tests/ -v
```

## Why Page Object Model?

Locators and page logic are kept separate from test logic. If the site's UI changes, only the page object needs updating — not every test that touches that element. This is the standard approach used in real-world test automation frameworks.

## What I'd add next

- Cross-browser testing (Firefox, WebKit)
- Parallel test execution
- Allure/HTML test reporting
- API-level tests alongside UI tests
- Data-driven tests using parametrize for multiple user types

## About this project

Built as a hands-on portfolio project while learning test automation, to practice writing maintainable, real-world-style automated tests rather than one-off scripts.
