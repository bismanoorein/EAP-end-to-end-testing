from datetime import datetime
import time
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from utilities.util import generate_email_with_time_stamp


@pytest.fixture
def browser():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


def test_register_with_all_fields(browser:webdriver):  
   signup=RegisterPage(browser)
   signup.open()
   signup.signup_form()

 
   #asserting that the browser title is correct
   title= browser.title
   print(title)
   time.sleep(5)
   sucsmsg= browser.find_element(By.XPATH,"//p[@class='form-success signUp-success' and @id='signUp-success']")
   textmsg=sucsmsg.text
    
   # Print the total number of homes displayed
   print("You have registered with EAP succefully:",textmsg)
    
    # Assert that the total homes element is displayed
   assert sucsmsg.is_displayed()
   

def test_register_with_empty_fields(browser:webdriver):  
   signup=RegisterPage(browser)
   signup.open()  
   
   time.sleep(3)
   browser.execute_script('$("#myModal3").modal("show")')       
   browser.execute_script('$("#sign-up-btn").trigger("click")')
   assert browser.find_element(By.ID, "fname-error").is_displayed
   assert browser.find_element(By.ID, "lname-error").is_displayed
   assert browser.find_element(By.ID, "email2-error").is_displayed
   assert browser.find_element(By.ID, "new_password-error").is_displayed
   assert browser.find_element(By.ID, "password_confirmation-error").is_displayed
   assert browser.find_element(By.ID, "check-error").is_displayed




