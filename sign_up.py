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


# generate globla email
random_email = str(random.randint(0,99999)) 
newemail_="bisma.test+"+random_email+"@gmail.com"
# Launch browser and navigate to website

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("http://127.0.0.1:8000/")

# get title of page
wait = WebDriverWait(driver, 10)
element = wait.until(EC.title_contains("estateagentpower"))
title=driver.title
print(title)

#wait for website to load property
#time.sleep(5)
# Wait for the next page to load (adjust the timeout as needed)
time.sleep(5)

#accept cookies
driver.find_element(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']").click()

# select random option
def random_option(list):
    random_option = random.choice(list)
    print(random_option)
    return random_option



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
    driver.execute_script('$("#myModal2").modal("show")')
    driver.find_element(By.ID,"LoginToRegModal").click()

    # fill the signup form
    first_name = driver.find_element(By.ID, "fname")
    first_name.send_keys("FirstName")
 
    last_name = driver.find_element(By.ID, "lname")
    last_name.send_keys("LastName")
 
    
    email = driver.find_element(By.ID, "email2")
    email.send_keys(newemail_)

 
    password = driver.find_element(By.ID, "new_password")
    password.send_keys("Auto123@")
 
    password_confirm = driver.find_element(By.ID, "password_confirmation")
    password_confirm.send_keys("Auto123@")
 
 
    terms = driver.find_element(By.XPATH, "//input[@id='check' and  @class='form-check-input']")
    terms.click()
    
    auto=driver.find_element(By.XPATH,"//input[@id='auto']")
    driver.execute_script("arguments[0].setAttribute('value', 'YES')", auto)
    
    
    login_button = driver.find_element(By.ID,"sign-up-btn")
    login_button.click()
 
    #asserting that the browser title is correct
    title= driver.title
    print(title)
    time.sleep(5)
    sucsmsg= driver.find_element(By.XPATH,"//p[@class='form-success signUp-success' and @id='signUp-success']")
    textmsg=sucsmsg.text
    
    #actualUrl="https://test.estateagentpower.com/#sign-up"
    #expectedUrl= driver.getCurrentUrl()
    #Assert.assertEquals(expectedUrl,actualUrl)

    if "successfully" in textmsg:
        print("Sign up successfully")
    else:
        print("Signup again")    
    #return newemail_
    
        
    

test_sign_up()   

loginStatus = loginTest(newemail_, "Auto123@")
if loginStatus:
    print("Login Successful")
    
    
    
else:
    print("Login Failed")
    
    


time.sleep(5)

driver.close()