import random
import time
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
from selenium.common.exceptions import ElementNotInteractableException
import sign_up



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
 


def generate_random_phone_number():
    
    first_digit = str(random.randint(7, 9)) 
    rest_of_number = str(random.randint(100000000, 999999999)).zfill(9)
    phone_number = first_digit + rest_of_number
    return phone_number
    

time.sleep(3)


# FIll basic details
def  submit_profile():
    driver.get("https://test.estateagentpower.com/profile")
    time.sleep(5)
    
    verification=driver.find_element(By.XPATH,"//div[@data-target='#verification-part']//button[@id='verification-part-trigger' ]")
    
    # check if user is on verification tab
    if verification:   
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

    # Enter phone number
    
    phno=driver.find_element(By.ID, "phone_number")
    phno.click()
    phno.clear()
    random_phone_number = generate_random_phone_number()
    number = "+91"+random_phone_number
    phno.send_keys(number)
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
    time.sleep(3)
    #confirm=driver.find_element(By.CLASS_NAME,"swal-button swal-button--confirm")
    confirm=driver.find_element(By.XPATH,"//div[@class='swal-modal']//button[@class='swal-button swal-button--confirm' ]")
    driver.execute_script("arguments[0].click();", confirm)
    time.sleep(2)
    

     
    dob=driver.find_element(By.ID, "date_of_birth")
    dob.click()
    dob.clear()

    driver.find_element(By.ID, "date_of_birth").send_keys("27051999")
 
    driver.find_element(By.ID, "place_of_birth").click()
    driver.find_element(By.ID, "place_of_birth").send_keys("London")

    #upload ID and id proof
    id= driver.find_element(By.XPATH,"//input[@class='form-control fileInput' and @name='identity_proof']")
    id.send_keys("D:\Digitsc\download.jpg")

    #upload ID and adress proof
    add_proof= driver.find_element(By.XPATH,"//input[@class='form-control fileInput' and @name='address_proof']")
    add_proof.send_keys("D:\Digitsc\download.jpg")
   
    
    
    # enter address
    address=driver.find_element(By.ID, "input")
    address.send_keys("London") 
   
    time.sleep(5)
    #slect random address from london
    html_list = driver.find_elements(By.CLASS_NAME,"suggestion-item")
    random_num = random.choice(html_list)
    driver.execute_script("arguments[0].click();", random_num)
    
    time.sleep(5) 

    #select city from dropdown if not selected
    city_list=Select(driver.find_element(By.NAME,"city"))
    print(city_list.all_selected_options)
    city_list.select_by_value('London')
    time.sleep(4)

   #Save and navigate to verification tab

    try:
        driver.find_element(By.CSS_SELECTOR, ".suggestion-item:nth-child(4)").click()
        
    except ElementNotInteractableException:
      driver.execute_script('$("#btn-save-next-profile").trigger("click")')
      driver.execute_script('$("#verify_profile").trigger("click")')
      time.sleep(3)
     
      driver.find_element(By.XPATH, "//input[@type='radio' and @value='email']").click()
      driver.find_element(By.CSS_SELECTOR, ".form-check:nth-child(3) > .form-check-label").click()
      driver.find_element(By.NAME, "verification_mode").click()
      driver.find_element(By.ID, "btn-initiate-verification").click()
      confirm=driver.find_element(By.XPATH,"//div[@class='swal-modal']//button[@class='swal-button swal-button--confirm' ]")
      driver.execute_script("arguments[0].click();", confirm)
      time.sleep(2)

      
      
    
   
    
       

sign_up()
email=sign_up.test_sign_up()
    
loginStatus = loginTest(email, "Auto123@")
if loginStatus:
    print("Login Successful")
    submit_profile()
       
    
else:
    print("Login Failed")
    

driver.quit()
