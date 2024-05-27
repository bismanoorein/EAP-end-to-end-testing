import datetime
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class LoginPage:
    def __init__(self, driver):
        self.browser = driver
        #self.url = "https://test.estateagentpower.com/"
        self.url="http://local.estateagentpower.com/"
    
    

        # Locators
        self.email_input = (By.ID, "email_login")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "btnFetch")

    def open(self):
        self.browser.get(self.url)

    def login(self, email, password):
        self.browser.execute_script('$("#myModal2").modal("show")')
        enter_email=self.browser.find_element(*self.email_input)
        enter_email.send_keys(Keys.CONTROL + 'a')
        enter_email.send_keys(email)
        self.browser.find_element(*self.password_input).send_keys(password)
        self.browser.find_element(*self.login_button).click()
              
        time.sleep(3)
        enter_pass=self.browser.find_element(*self.password_input)
        enter_pass.send_keys(Keys.CONTROL + 'a')
        time.sleep(3)
        enter_pass.send_keys(password)        
        self.browser.execute_script('$("#btnFetch").trigger("click")')  
