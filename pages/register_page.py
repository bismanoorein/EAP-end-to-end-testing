import json
import time
from selenium.webdriver.common.by import By

from utilities.util import generate_email_with_time_stamp

class RegisterPage:
    def __init__(self, driver):
        self.browser = driver
        #self.url = "https://test.estateagentpower.com/"
        #self.url="http://estateagentpower.test/"
        
    
    

  # Locators
        self.email_input = (By.ID, "email_login")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "btnFetch")
        self.first_name = (By.ID, "fname")
        self.last_name = (By.ID, "lname")
        self.email = (By.ID, "email2")   
        self.password = (By.ID, "new_password")
        self.password_confirm = (By.ID, "password_confirmation")
        self.terms =(By.XPATH, "//input[@id='check' and  @class='form-check-input']")
        self.auto=(By.XPATH,"//input[@id='auto']")

    def open(self):
        self.browser.get(self.url)
    
    # fill the signup form
    def signup_form(self):  
        time.sleep(3)
        #self.browser.execute_script('$("#loginModal").modal("show")')
        self.browser.execute_script('$("#signupModal").modal("show")')       
        self.browser.find_element(*self.first_name).send_keys("FirstName")      
        self.browser.find_element(*self.last_name).send_keys("LastName")    
                     
        new_email=generate_email_with_time_stamp()
        self.browser.find_element(*self.email).send_keys(new_email)

        self.browser.find_element(*self.password).send_keys("Auto123@")       
        self.browser.find_element(*self.password_confirm).send_keys("Auto123@")
        self.browser.find_element(*self.terms).click()
        auto=self.browser.find_element(By.XPATH,"//input[@id='auto']")
        self.browser.execute_script("arguments[0].setAttribute('value', 'YES')", auto)
                  
        self.browser.execute_script('$("#sign-up-btn").trigger("click")')
        time.sleep(3)
         

        new_valid_login =  {
              'email_address': new_email,
              'password': 'Auto123@'
                           }
         # Load existing data from JSON
        try:
            with open('configurations/test.json', 'r') as file:
                data = json.load(file)
        except FileNotFoundError:            
               data = {
              "valid_logindetails": []
    
             }

     # Append new login details to respective lists
        data['valid_logindetails'].append(new_valid_login)


        # Write updated data back to JSON
        with open('configurations/test.json', 'w') as file:
            json.dump(data, file, indent=4)
       
    