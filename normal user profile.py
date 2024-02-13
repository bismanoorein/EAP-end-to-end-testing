import random as r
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
import autoit
import os
from selenium.webdriver.common.action_chains import ActionChains 
from seleniumbase import BaseCase
import datetime
from selenium.common.exceptions import NoSuchElementException

# Launch browser and navigate to website

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("https://test.estateagentpower.com")
time.sleep(5)
#accept cookies
driver.find_element(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']").click()

# Ask email and passowrd to login first time
'''user_fname=input("What is your name ?\n")
user_lname=input("What is your name ?\n")
phone_number=input("What is your contact number ?\n")

email= input('Please enter your  new regiered email?\n')
password=input('Please enter password?\n')'''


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
 
def generate_phonenum():

   ph_no = [] 
  
   # the first number should be in the range of 7 to 9 
   ph_no.append(r.randint(7, 9)) 
  
  # the for loop is used to append the other 9 numbers. 
  # the other 9 numbers can be in the range of 0 to 9. 
   for i in range(1, 10): 
    ph_no.append(r.randint(0, 9)) 
  
  # printing the number 
   for i in ph_no: 
    print(i, end="") 
    return ph_no

def generate_random_numbers(count, min_value, max_value):
    """
    Generate a list of random integers within a given range.
    Args:
        count (int): The number of random integers to generate.
        min_value (int): The minimum value for the random integers.
        max_value (int): The maximum value for the random integers.
    Returns:
        list: A list of random integers.
    """
    random_numbers = [r.randint(min_value, max_value) for _ in range(count)]
    return random_numbers
   # Example usage:
    random_numbers = generate_random_numbers(10, 1, 100)
    print(random_numbers)
   
# wait for page to load properly
time.sleep(5)


# FIll basic details
def  submit_profile():
    driver.get("https://test.estateagentpower.com/profile")
    time.sleep(5)
    
    #driver.execute_script("moveToStep(1))")

    driver.find_element(By.XPATH,"//div[@id='verification-part']//span[@class='btn btn-rounded btn-link mx-1']").click()
    
    fname=driver.find_element(By.ID, "first_name")
    fname.click()
    fname.send_keys(Keys.CONTROL + 'a')
    fname.send_keys("Automated")
     
    lname=driver.find_element(By.ID, "last_name")
    lname.click()
    lname.send_keys(Keys.CONTROL + 'a')
    lname.send_keys("Account")

    phno=driver.find_element(By.ID, "phone_number")
    phno.click()
   
    phno.clear()
    ph_no="+91856235687"
    phno.send_keys("+918568528548")
    time.sleep(2)

    driver.find_element(By.ID, "verify_button").click()
    time.sleep(2)
    element = driver.find_element(By.ID, "verify_button")
    actions = ActionChains(driver)
    actions.move_to_element(element).perform()
    element = driver.find_element(By.CSS_SELECTOR, "body")
    
    driver.find_element(By.ID, "otp").click()
    driver.find_element(By.ID, "otp").send_keys("8555")
    driver.find_element(By.ID, "submit_otp_button").click()
    driver.find_element(By.CSS_SELECTOR, ".swal-button").click()
    time.sleep(2)
    
    
    dob=driver.find_element(By.ID, "date_of_birth")
    dob.click()
    dob.clear()

    driver.find_element(By.ID, "date_of_birth").send_keys("27051999")
 
    driver.find_element(By.ID, "place_of_birth").click()
    driver.find_element(By.ID, "place_of_birth").send_keys("London")
   
    address=driver.find_element(By.ID, "input")
    address.click()
    address.clear()
    address.send_keys("London")

    driver.find_element(By.CSS_SELECTOR, ".suggestion-item:nth-child(4)").click()
    driver.find_element(By.ID, "btn-save-profile").click()
    driver.execute_script("window.scrollTo(0,593.5999755859375)")
    driver.find_element(By.ID, "identity_proof").click()
    driver.find_element(By.ID, "identity_proof").send_keys("C:\\fakepath\\download.jpg")
    driver.find_element(By.ID, "address_proof").click()
    driver.find_element(By.ID, "address_proof").send_keys("C:\\fakepath\\download.jpg")
    driver.find_element(By.ID, "btn-save-profile").click()
    driver.find_element(By.CSS_SELECTOR, ".swal-button").click()
    driver.find_element(By.ID, "btn-save-next-profile").click()
    driver.find_element(By.CSS_SELECTOR, ".form-check:nth-child(3) > .form-check-label").click()
    driver.find_element(By.NAME, "verification_mode").click()
    driver.find_element(By.ID, "btn-initiate-verification").click()
    driver.find_element(By.CSS_SELECTOR, ".swal-button").click()
     
    
       


    
loginStatus = loginTest("Bisma.Noorein+Afeb12@digitsc.in", "Test123@")
if loginStatus:
    print("Login Successful")
    submit_profile()
       
    
else:
    print("Login Failed")
    


