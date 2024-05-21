
import datetime
import time
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage

@pytest.fixture
def browser():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()

def test_login_with_valid_credentials(browser: webdriver):
   login_page = LoginPage(browser)
   login_page.open()
   time.sleep(5)
   browser.execute_script('$("#myModal2").modal("show")')
   element = browser.find_element(By.ID, "email_login")
   element.send_keys(Keys.CONTROL + 'a')
   element.send_keys("bisma.test@gmail.com")        
   time.sleep(3)
   element = browser.find_element(By.ID, "password")
   element.send_keys(Keys.CONTROL + 'a')
   time.sleep(3)
   element.send_keys("Test123@")        
   browser.execute_script('$("#btnFetch").trigger("click")')  

   # Wait for the next page to load (adjust the timeout as needed)
   time.sleep(5)

   assert browser.find_element(By.LINK_TEXT, "My Account").is_displayed()

def test_login_with_invalid_email_and_valid_password(browser: webdriver):
   login_page = LoginPage(browser)
   login_page.open()
   time.sleep(5)
   browser.execute_script('$("#myModal2").modal("show")')
   element = browser.find_element(By.ID, "email_login")
   element.send_keys(Keys.CONTROL + 'a')
   element.send_keys("bisma.tes@gmail.com")        
   time.sleep(3)
   element = browser.find_element(By.ID, "password")
   element.send_keys(Keys.CONTROL + 'a')
   time.sleep(3)
   element.send_keys("Test123@")        
   browser.execute_script('$("#btnFetch").trigger("click")')  

   
   #assert driver.find_element(By.ID, "addloginbtn").is_displayed
   assert browser.find_element(By.CLASS_NAME, "signin-form-errors").is_displayed






def test_successful_login(browser: WebDriver):
    login_page = LoginPage(browser)
    login_page.open()
    time.sleep(5)
    browser.execute_script('$("#myModal2").modal("show")')
       
    # Enter email and password
    email = "bisma.test@gmail.com"
    password = "Test123@"
    
    login_page.login(email, password)
           
    # Add assertions to verify successful login and redirection to the dashboard
    assert browser.find_element(By.LINK_TEXT,"My Account").is_displayed()

def test_login_with_invalid_email_and_valid_password(browser: WebDriver):
    login_page = LoginPage(browser)
    login_page.open()
    time.sleep(5)
    browser.execute_script('$("#myModal2").modal("show")')
       
    # Enter email and password
    email = "bisma.tes@gmail.com"
    password = "Test123@"
    
    login_page.login(email, password)
            
    # Add assertions to verify successful login and redirection to the dashboard
    assert browser.find_element(By.CLASS_NAME, "signin-form-errors").is_displayed