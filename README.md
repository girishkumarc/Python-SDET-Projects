# Python Selenium Hybrid Framework

Login tests for https://www.saucedemo.com/ using Page Object Model, keyword-driven
and data-driven (JSON, Excel) testing, with pytest.

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

Needs Python 3.10+ and Chrome, Firefox or Edge.

## Run
    pytest                                   # Chrome
    pytest --browser firefox --headless
    pytest --env staging
    pytest tests/test_excel_login.py

The `TEST_BROWSER`, `TEST_ENV` and `BASE_URL` environment variables also work.
`staging` points to the same demo URL as `qa`; change it in `config/environments.json`.

## Reports
HTML: `reports/report.html`. Failed tests save a screenshot in `screenshots/`.

Allure (needs the Allure command-line tool):

    pytest --alluredir=allure-results
    allure serve allure-results

## CI
GitHub Actions runs the tests in headless Chrome and Firefox on pushes and pull requests to `main`.
