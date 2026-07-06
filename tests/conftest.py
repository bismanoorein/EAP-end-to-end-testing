import csv
import json
import time
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utilities import ReadConfigurations


ROOT_DIR = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT_DIR / "Configurations"
DOCS_DIR = ROOT_DIR / "Docs"
CSV_FILE = DOCS_DIR / "test_results.csv"

browser = None


def pytest_sessionstart(session):
    DOCS_DIR.mkdir(exist_ok=True)
    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
    print(f"Initialized CSV log at: {CSV_FILE}")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    start_time = time.time()
    outcome = yield
    result = outcome.get_result()

    if result.when == "call":
        test_name = item.name
        status = result.outcome.capitalize()
        duration = f"{time.time() - start_time:.2f}s"

        if browser:
            performance_data = browser.execute_script("return window.performance.timing;")
            page_load_time = performance_data["loadEventEnd"] - performance_data["navigationStart"]
            duration = f"{page_load_time / 1000:.2f} seconds"
            print(f"Page load time is {duration}")

        created_at = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(start_time))

        with open(CSV_FILE, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([test_name, status, duration, created_at])


@pytest.fixture(scope="class")
def test_data():
    file_path = CONFIG_DIR / "test.json"
    with open(file_path, "r") as file:
        return json.load(file)


@pytest.fixture(scope="class")
def prelogin_urls():
    file_path = CONFIG_DIR / "test_prelogin_urls.json"
    with open(file_path, "r") as file:
        return json.load(file)


@pytest.fixture(scope="class")
def setup_and_teardown(request):
    driver = ReadConfigurations.read_configuration("basic info", "browser")
    device = ReadConfigurations.read_configuration("basic info", "device")

    global browser
    browser = None

    if driver == "chrome":
        if device == "mobile":
            mobile_emulation = {"deviceName": "iPhone 12 Pro"}
            chrome_options = Options()
            chrome_options.add_argument("--force-device-scale-factor=0.9")
            chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)
            browser = webdriver.Chrome(options=chrome_options)
        else:
            browser = webdriver.Chrome()
    elif driver == "firefox":
        browser = webdriver.Firefox()
    elif driver == "edge":
        browser = webdriver.Edge()
    else:
        raise ValueError("Provide a valid browser name: chrome/firefox/edge")

    browser.maximize_window()
    app_url = ReadConfigurations.read_configuration("basic info", "url")
    browser.get(app_url)

    request.cls.browser = browser
    yield
    browser.quit()
