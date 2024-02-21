from ast import Assert
import random
from typing import Self
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.common.action_chains import ActionChains 
from seleniumbase import BaseCase
import datetime

# Launch browser and navigate to website

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("http://127.0.0.1:8000/auser/register")

# get title of page

wait = WebDriverWait(driver,5)
element = wait.until(EC.title_contains("estateagentpower"))
title=driver.title
if "Affiliators" in title:
    print("Website landed")



#accept cookies
#driver.find_element(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']").click()

# select random option
def random_option(list):
    random_option = random.choice(list)
    print(random_option)
    return random_option

# Wait for the next page to load (adjust the timeout as needed)
time.sleep(5)

def loginTest(username, password):
 driver.refresh()
 driver.execute_script('$("#myModal2").modal("show")')

 element = driver.find_element(By.ID, "email_login")
 element.send_keys(Keys.CONTROL + 'a')
 element.send_keys(username)
    
 time.sleep(3)
 element = driver.find_element(By.ID, "password")
 element.send_keys(Keys.CONTROL + 'a')
 time.sleep(3)
 element.send_keys(password)
    
 driver.execute_script('$("#btnFetch").trigger("click")')
    
 # Wait for the next page to load (adjust the timeout as needed)
 time.sleep(5)
    
 try:
        element = driver.find_element(By.CLASS_NAME, "pro-name")
        return True
 except:
        return False


def test_sign_up():
   
    time.sleep(5)
    

    #filling in the form
    first_name = driver.find_element(By.ID, "fname")
    first_name.send_keys("FirstName")
 
    last_name = driver.find_element(By.ID, "lname")
    last_name.send_keys("LastName")
 
    random_email = str(random.randint(0,99999)) 
    newemail_="bisma.test+"+random_email+"auser@gmail.com"
 
    email = driver.find_element(By.ID, "email")
    email.send_keys(newemail_)

 
    password = driver.find_element(By.ID, "password")
    password.send_keys("Auto123@")
 
    password_confirm = driver.find_element(By.ID, "password_confirmation")
    password_confirm.send_keys("Auto123@")
         
    auto=driver.find_element(By.XPATH,"//input[@id='auto']")
    driver.execute_script("arguments[0].setAttribute('value', 'YES')", auto)
    
    
    login_button = driver.find_element(By.XPATH,"//button[@type='submit' and @id='btn-change-email']")
    driver.execute_script("arguments[0].click();", login_button)
 
    #asserting that signup
    verification=driver.find_element(By.XPATH,"//div[@class='alert alert-success']")
    text=verification.text()
    
    if "completed successfully" in text:
       print("Sign up succesfully")
    else:
        print("Signup again")
    
    return newemail_
   
    
   
        
    

   

email=test_sign_up()
loginStatus = loginTest(email, "Auto123@")
if loginStatus:
    print("Login Successful")
    
    
else:
    print("Login Failed")
    test_sign_up()
    


time.sleep(10)

driver.close()