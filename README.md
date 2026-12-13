# Selenium Python Framework

A small learning project for browser UI automation with Python, Selenium, and pytest. It demonstrates a Page Object Model around the public OrangeHRM demo login and produces a self-contained HTML report.

> This is a practice framework, not a production test suite. The smoke test depends on a third-party demo site and its availability. Never use real user accounts or production data.

## Included

- A page object for the demo login form
- A pytest browser fixture with Chrome and Firefox options
- A smoke test that waits for the dashboard after login
- HTML test reports and shared demo configuration

## Requirements

- Python 3.10 or newer
- Chrome or Firefox
- Network access to install Python dependencies and the matching WebDriver

## Quick start

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
pytest --browser=chrome --headless
```

To use Firefox, run `pytest --browser=firefox --headless`. Omit `--headless` to watch the browser.

The self-contained report is written to `pytest_reports/report.html`.

## Layout

```text
pages/                  Page Object Model classes
tests/                  pytest fixtures and smoke tests
utils/test_data.py      Demo target and test account configuration
pytest.ini              pytest markers and HTML report options
requirements.txt        Python dependencies
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep browser tests small and avoid personal or production accounts.
