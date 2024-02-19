import math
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


def place_offer():
    properties=driver.find_elements(By.XPATH,"//div[@class='properties-list row']")

    time.sleep(5)
    list=driver.find_elements(By.XPATH,"//div[@class='property-card-img']//label[ @class='label-status bg-success']")
               
    time.sleep(5)
        

    #random_num = random.sample(list,3)
    random_num=random.choice(list)
    text=random_num.text
    print(text)
    status=text.__contains__("ON SALE")
    
    if status:       
              
      action = ActionChains(driver)
      action.click(random_num).perform()   
      action.double_click(random_num)
      driver.execute_script("arguments[0].click();", random_num)
    else:
      driver.back()
      random_num.click()
         
                        
    # wait for property details page to be  loaded properly   
    time.sleep(5)


    actual_price_ele=driver.find_element(By.XPATH,"//div[@class='proprtie-price']//h4[@class='blue-color']")
    actual_price= actual_price_ele.text
    actual_price=actual_price.replace(",","").replace("£","")
    print(actual_price)

    
    place_offer_button=driver.find_element(By.XPATH,"//*[@id='placeoffer']")
    if place_offer_button:
         place_offer_button.click()
    
         
              
    time.sleep(5)
    
    try:
        element = driver.find_element(By.CLASS_NAME, "pro-name")    
    except NoSuchElementException:
               loginTest("bisma.test@gmail.com", "Test123@")
    time.sleep(5)           

    nO=driver.find_element(By.XPATH,"//input[@type='radio' and @id='0']")
    nO.click()

    input_price=driver.find_element(By.XPATH,"//label[@class='form-label']")
    if input_price.text=="Please enter your offer":
         price=driver.find_element(By.XPATH,"//input[@id='offer_price']")
         # offer_price=int(actual_price)/2
         offer_price=int(actual_price)
         price.send_keys(int(offer_price))

    #next=driver.find_element(By.XPATH,"//button[@type='button' and @class='btn btn-sm btn-warning btn-rounded px-4']")
    #driver.execute_script("arguments[0].click();", next)
    driver.execute_script('$("#sub1").trigger("click")')
    # wait for page load 
    time.sleep(5)
    driver.execute_script('$("#1").trigger("click")')
    driver.execute_script('$("#agent").trigger("click")')
    
    submit=driver.find_element(By.XPATH,"//button[@type='submit' and @id='submit_offer']")
    driver.execute_script("arguments[0].click();", submit)
    time.sleep(10)
    driver.execute_script('$("#confirm_form").trigger("click")')
    driver.execute_script('$("#accept_terms").trigger("click")')
    driver.execute_script('$("#submit_buyer_agreement").trigger("click")')

def payment():
     driver.execute_script('$(".paypal-button-text true").trigger("click")')
    
     card_no=driver.find_element(By.ID,"credit-card-number")
     card_no.send_keys("4111 1111 1111 1111")

     exp_date=driver.find_element(By.ID,"expiry-date")
     exp_date.send_keys("0526")

     csv=driver.find_element(By.ID,"credit-card-security")
     csv.send_keys("111")





     


    
    



        

place_offer()
payment()

loginStatus = loginTest("bisma.test@gmail.com", "Test123@")
if loginStatus:
    print("Login Successful")
    