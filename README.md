# EAP Tests

Automation test suite for Estate Agent Power. The project uses Python, pytest, Selenium WebDriver, page object classes, and Allure-compatible test artifacts to cover web, mobile-emulated, SEO, API, registration, login, profile, valuation, and add-property flows.

## Project Structure

```text
Configurations/      Runtime config and test data
Docs/                Test assets, reports, URLs, and CSV outputs
allure_results/      Generated screenshots and Allure-related artifacts
pages/               Page object models and reusable page actions
tests/               pytest test suites
utilities/           Shared helpers and configuration readers
```

## Prerequisites

- Python 3.10+
- Google Chrome, Firefox, or Microsoft Edge
- Matching browser driver support through Selenium Manager or locally installed drivers
- Python packages used by the suite:
  - `pytest`
  - `selenium`
  - `allure-pytest`
  - `requests`
  - `autoit` / `pyautoit` if running file-upload flows that use AutoIt

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
pip install pytest selenium allure-pytest requests pyautoit
```

## Configuration

Update `Configurations/config.ini` before running tests:

```ini
[basic info]
browser=chrome
device=web
url=https://test.estateagentpower.com
```

Supported browser values in the fixture are `chrome`, `firefox`, and `edge`. Set `device=mobile` to run Chrome with mobile emulation, or `device=web` for desktop browser tests.

Test data is loaded from `Configurations/test.json`. Some fixtures currently reference this repository by absolute local path, so keep the checkout path consistent or update the paths in `tests/conftest.py` if the project is moved.

## Running Tests

Run the full suite:

```powershell
pytest
```

Run only web tests:

```powershell
pytest tests\web
```

Run only mobile tests:

```powershell
pytest tests\mobile
```

Run a single test file:

```powershell
pytest tests\web\test_Login.py
```

Generate Allure result files:

```powershell
pytest --alluredir=allure_results
```

## Reports and Outputs

- Screenshots and Allure artifacts are stored in `allure_results/`.
- CSV test timing/status output is written to `Docs/test_results.csv`.
- Static report files and test assets live in `Docs/`.

## Notes

- The suite launches real browsers and tests against the configured environment URL.
- Some tests depend on external site state, valid credentials, uploaded documents, and generated test data.
- Keep sensitive data out of commits when updating files under `Configurations/`.
