import time
from selenium.webdriver.common.by import By

from utilities.util import generate_email_with_time_stamp

class RegisterPage:
    def __init__(self, driver):
        self.browser = driver
        #self.url = "https://test.estateagentpower.com/"
        self.url="http://local.estateagentpower.com/"
        
    
    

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
        self.browser.execute_script('$("#myModal3").modal("show")')       
        self.browser.find_element(*self.first_name).send_keys("FirstName")      
        self.browser.find_element(*self.last_name).send_keys("LastName")    
                     
        new_email=generate_email_with_time_stamp()
        self.browser.find_element(*self.email).send_keys(new_email)

        self.browser.find_element(*self.password).send_keys("Auto123@")       
        self.browser.find_element(*self.password_confirm).send_keys("Auto123@")
        self.browser.find_element(*self.terms).click()
        
                   
        #auto_flag= self.browser.get(self.auto)
        #self.browser.execute_script("arguments[0].setAttribute('value', 'YES')", auto_flag)
           
        self.browser.execute_script('$("#sign-up-btn").trigger("click")')
        time.sleep(3)
    
    