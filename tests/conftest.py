import csv
import os
import time
from urllib import request
import pytest
import allure
import pytest
from allure_commons.types import AttachmentType
from selenium import webdriver
from utilities import ReadConfigurations
import json
from selenium.webdriver.chrome.options import Options

csv_file = r"C:\Users\dell\VSCode\eap-tests\Docs\test_results.csv"

# This runs once when pytest session starts
def pytest_sessionstart(session):
    with open(csv_file, mode='a', newline='') as file:
        writer = csv.writer(file)
        #writer.writerow(['Test Name', 'Status', 'Duration'])
    print(f"Initialized CSV log at: {csv_file}")

# @pytest.fixture(scope="class")
# def login_as_agent(self):
#         from pages.web.login_page import LoginPage
#         login_page = LoginPage(self.browser)
#         latest_valid_login = self.test_data['valid_agent_logindetails'][-1]
#         login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
#         assert login_page.retrieve_success_message(), "Login failed!"
#         return login_page    

# This runs for every test and logs result
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    start_time = time.time()
    outcome = yield
    result = outcome.get_result()

    if result.when == "call":
        test_name = item.name
        status = result.outcome.capitalize()  # Passed / Failed / Skipped
        performance_data = browser.execute_script("""
                    return window.performance.timing; """)
                # Calculate page load time
        page_load_time = performance_data['loadEventEnd'] - performance_data['navigationStart']

                # Print the page load time
        print(f"Page load time is {page_load_time / 1000:.2f} seconds")
        duration=f"{page_load_time / 1000:.2f} seconds"
        created_at = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(start_time))
        #duration = f"{(time.time() - start_time):.2f}s"

        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([test_name, status, duration, created_at])


@pytest.fixture(scope="class")
def test_data():
    # base_dir = os.path.dirname(os.path.abspath(__file__))
    # config_dir = os.path.join(base_dir, 'Configurations')
    # file_path = os.path.join(config_dir, 'test.json')
    base_dir= r"C:\Users\dell\VSCode\eap-tests"
    config_dir = os.path.join(base_dir, 'Configurations')
    file_path = os.path.join(config_dir, 'test.json')
    with open(file_path, 'r') as file:
        return json.load(file)
    
@pytest.fixture(scope="class")
def prelogin_urls():
    base_dir= r"C:\Users\dell\VSCode\eap-tests"
    config_dir = os.path.join(base_dir, 'Configurations')
    file_path = os.path.join(config_dir, 'test.json')
    with open(file_path, 'r') as file:
        return json.load(file)
  


@pytest.fixture(scope="class")
def setup_and_teardown(request):
    driver = ReadConfigurations.read_configuration("basic info","browser")
    device = ReadConfigurations.read_configuration("basic info","device")
    global browser
    browser = None
    if driver.__eq__("chrome"):
        # # Set up mobile emulation for Chrome
        if device.__eq__("mobile"):
           mobile_emulation = {
                "deviceName": "iPhone 12 Pro",  # You can choose other device names    
   
            }
           chrome_options = Options()
           # Set Chrome zoom level to 50%
           chrome_options.add_argument("--force-device-scale-factor=0.9")
           chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)
          # Pass chrome_options when initializing the Chrome WebDriver
          # chrome_options = Options()
           browser = webdriver.Chrome(options=chrome_options)
        else:
           browser = webdriver.Chrome()
    elif driver.__eq__("firefox"):
        browser = webdriver.Firefox()
    elif driver.__eq__("edge"):
        browser = webdriver.Edge()
    else:
        print("Provide a valid browser name from this list chrome/firefox/edge")
    
     
    browser.maximize_window()   
    app_url = ReadConfigurations.read_configuration("basic info","url")
    browser.get(app_url) 
    
    request.cls.browser = browser
    yield
    browser.quit()



