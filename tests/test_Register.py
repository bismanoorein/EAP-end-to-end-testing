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
from utilities.util import generate_email_with_time_stamp


@pytest.fixture
def browser():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


def test_register_with_all_fields(browser:webdriver):
  
   #browser.get("https://test.estateagentpower.com/")
   browser.get("http://local.estateagentpower.com/")
   time.sleep(5)
   browser.execute_script('$("#myModal3").modal("show")')
   
    
    # fill the signup form
   first_name = browser.find_element(By.ID, "fname")
   first_name.send_keys("FirstName")
 
   last_name = browser.find_element(By.ID, "lname")
   last_name.send_keys("LastName")
 
    
   email = browser.find_element(By.ID, "email2")   
   new_email=generate_email_with_time_stamp()
   email.send_keys(new_email)

 
   password = browser.find_element(By.ID, "new_password")
   password.send_keys("Auto123@")
 
   password_confirm = browser.find_element(By.ID, "password_confirmation")
   password_confirm.send_keys("Auto123@")
 
 
   terms = browser.find_element(By.XPATH, "//input[@id='check' and  @class='form-check-input']")
   terms.click()
    
   auto=browser.find_element(By.XPATH,"//input[@id='auto']")
   browser.execute_script("arguments[0].setAttribute('value', 'YES')", auto)
    
    
   browser.execute_script('$("#sign-up-btn").trigger("click")')
   time.sleep(3)
    
    
 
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
   return new_email

def test_register_with_empty_fields(browser:webdriver):
   browser.get("https://test.estateagentpower.com/")
   time.sleep(5)
   browser.execute_script('$("#myModal3").modal("show")')
   time.sleep(3)
   browser.execute_script('$("#sign-up-btn").trigger("click")')
   assert browser.find_element(By.ID, "fname-error").is_displayed
   assert browser.find_element(By.ID, "lname-error").is_displayed
   assert browser.find_element(By.ID, "email2-error").is_displayed
   assert browser.find_element(By.ID, "new_password-error").is_displayed
   assert browser.find_element(By.ID, "password_confirmation-error").is_displayed
   assert browser.find_element(By.ID, "check-error").is_displayed




