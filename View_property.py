from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import time
import autoit
import os
from selenium.webdriver.common.action_chains import ActionChains 
from seleniumbase import BaseCase
import datetime
import random
from selenium.common.exceptions import NoSuchElementException

# Launch browser and navigate to website

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("http://127.0.0.1:8000/search")
title=driver.title
print(title)


# Time to wait for loading website
time.sleep(5)

#accept cookies
driver.find_element(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']").click()

def random_option(list):
    random_option = random.choice(list)
    print(random_option)
    return random_option

def loginTest(username, password):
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


def view_property():
    properties=driver.find_elements(By.XPATH,"//div[@class='properties-list row']")
    list=driver.find_elements(By.XPATH,"//div[@class='property-card-img']//label[ @class='label-status bg-success']")
    for i in list:
         print(i.get_attribute('href'))
         print(i.text)
         
    time.sleep(5)
    print(properties.count)

    random_num = random.choice(properties)
    
    

    if random_num:
        text=random_num.text
        text.__contains__("ON SALE")
        
        
    action = ActionChains(driver)
    
    action.click(random_num).perform()   

                        
        
    time.sleep(5) 
    driver.find_element(By.XPATH,"//*[@id='placeoffer']").click()
    
    try:
        element = driver.find_element(By.CLASS_NAME, "pro-name")    
    except NoSuchElementException:
               loginTest("bisma.test@gmail.com", "Test123@")

    nO=driver.find_element(By.XPATH,"//input[@type='radio' and @id='0']")
    nO.click()

    input_price=driver.find_element(By.XPATH,"//label[@class='form-label']")
    if input_price.text=="Please enter your offer":
         price=driver.find_element(By.XPATH,"//input[@id='offer_price']")
         price.send_keys("600")

    driver.find_element(By.XPATH,"//button[@type='button' and @class='btn btn-sm btn-warning btn-rounded px-4']").click()
    

    
    



        

view_property()

loginStatus = loginTest("bisma.test@gmail.com", "Test123@")
if loginStatus:
    print("Login Successful")
    