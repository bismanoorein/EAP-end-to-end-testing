import os
import pytest
import allure
import pytest
from allure_commons.types import AttachmentType
from selenium import webdriver
from utilities import ReadConfigurations
import json
from selenium.webdriver.chrome.options import Options



@pytest.fixture()
def log_on_failure(request):
    yield
    item = request.node
    test_name = item.name  # Get the name of the test

    # Define the allure results folder for saving screenshots
    allure_folder = r"C:\Users\dell\VSCode\eap-tests\allure_results"
    if item.rep_call.failed:
        allure.attach(browser.get_screenshot_as_png(), name="failed_test",
                      attachment_type=AttachmentType.PNG)
        screenshot_path = os.path.join(allure_folder, f"{test_name}_failed.png")
        browser.save_screenshot(screenshot_path)
    else:
        allure.attach(browser.get_screenshot_as_png(), name="Pass_test",attachment_type=AttachmentType.PNG)
        screenshot_path = os.path.join(allure_folder, f"{test_name}_passed.png")
        browser.save_screenshot(screenshot_path)
        allure.attach.file(screenshot_path, name=f"{test_name}_passed", 
                           attachment_type=AttachmentType.PNG)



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

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
    return rep


@pytest.fixture(scope="class")
def setup_and_teardown(request):
    driver = ReadConfigurations.read_configuration("basic info","browser")
    global browser
    browser = None
    if driver.__eq__("chrome"):
        # # Set up mobile emulation for Chrome
    #     mobile_emulation = {
    #          #"deviceName": "iPhone 12 Pro"  # You can choose other device names
    #          "deviceMetrics": {
    #                 "width": 390,          # Width of iPhone 12 Pro screen
    #                 "height": 844,         # Height of iPhone 12 Pro screen
    #                 "pixelRatio": 3.0      # Pixel ratio for iPhone 12 Pro
    #                           },
    # "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1"
    #     }
    #     chrome_options = Options()
    #     # Set Chrome zoom level to 50%
    #     chrome_options.add_argument("--force-device-scale-factor=0.5")
    #     chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)

         #Pass chrome_options when initializing the Chrome WebDriver
        #chrome_options = Options()
        # browser = webdriver.Chrome(options=chrome_options)
        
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



