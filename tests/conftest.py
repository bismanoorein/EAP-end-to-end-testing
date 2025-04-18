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

csv_file = r"C:\Users\dell\VSCode\eap-tests\test_results.csv"

# This runs once when pytest session starts
def pytest_sessionstart(session):
    with open(csv_file, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Test Name', 'Status', 'Duration'])
    print(f"Initialized CSV log at: {csv_file}")

# This runs for every test and logs result
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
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
        #duration = f"{(time.time() - start_time):.2f}s"

        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([test_name, status, duration])

# # Initialize the CSV file only once (add this to conftest.py or top of your test file)
# def pytest_sessionstart(session):
#     with open('test_results.csv', mode='w', newline='') as file:
#         writer = csv.writer(file)
#         writer.writerow(['Test Name', 'Status', 'Duration'])

# # Hook into pytest's reporting mechanism
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     start_time = time.time()
#     outcome = yield
#     result = outcome.get_result()

#     if result.when == "call":  # Only log the actual test call, not setup/teardown
#         test_name = item.name
#         status = result.outcome  # 'passed', 'failed', or 'skipped'
#         duration = f"{(time.time() - start_time):.2f}s"

#         with open('test_results.csv', mode='a', newline='') as file:
#             writer = csv.writer(file)
#             writer.writerow([test_name, status.capitalize(), duration])

#         csv_file = r"C:\Users\dell\VSCode\eap-tests\test_results.csv"

#      # Writing to CSV
#         with open(csv_file, mode='w', newline='') as file:
#          writer = csv.DictWriter(file, fieldnames=['Test Name', 'Status', 'Duration'])
#          writer.writeheader()
#          for result in csv_file:
#           writer.writerow(result)

#     print(f"Test results written to {csv_file}")    

# @pytest.fixture()
# def log_on_failure(test_name, status, duration):
#     yield
#     with open('test_results.csv', mode='a', newline='') as file:
#         writer = csv.writer(file)
#         writer.writerow([test_name, status, duration])      
#         item = request.node
#         test_name = item.name  # Get the name of the test
   
    
      

    # # Define the allure results folder for saving screenshots
    # allure_folder = r"C:\Users\dell\VSCode\eap-tests\allure_results"
    # if item.rep_call.failed:
    #     allure.attach(browser.get_screenshot_as_png(), name="failed_test",
    #                   attachment_type=AttachmentType.PNG)
    #     screenshot_path = os.path.join(allure_folder, f"{test_name}_failed.png")
    #     browser.save_screenshot(screenshot_path)
    # else:
    #     allure.attach(browser.get_screenshot_as_png(), name="Pass_test",attachment_type=AttachmentType.PNG)
    #     screenshot_path = os.path.join(allure_folder, f"{test_name}_passed.png")
    #     browser.save_screenshot(screenshot_path)
    #     allure.attach.file(screenshot_path, name=f"{test_name}_passed", 
    #                        attachment_type=AttachmentType.PNG)



@pytest.fixture(scope="class")
def test_data():
    config_dir = os.path.join(os.path.dirname(__file__), '..', 'Configurations')
    file_path = os.path.join(config_dir, 'test.json')
    with open(file_path, 'r') as file:
        return json.load(file)
    
@pytest.fixture(scope="class")
def prelogin_urls():
    config_dir = os.path.join(os.path.dirname(__file__), '..', 'Configurations')
    file_path = os.path.join(config_dir, 'test.json')
    with open(file_path, 'r') as file:
        return json.load(file)
    #json_data = ReadConfigurations.read_json('test.json')
    #return json_data["prelogin_pages"]  

# @pytest.hookimpl(hookwrapper=True, tryfirst=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     rep = outcome.get_result()
#     setattr(item, "rep_" + rep.when, rep)
#     return rep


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
           chrome_options.add_argument("--force-device-scale-factor=0.8")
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



