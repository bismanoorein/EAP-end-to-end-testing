import datetime
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class LoginPage:
    def __init__(self, driver):
        self.browser = driver
        #self.url = "https://test.estateagentpower.com/"
        #self.url="http://estateagentpower.test/"
    
    

        # Locators
        self.email_input = (By.ID, "email_login")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "btnFetch")
        self.my_acc=(By.LINK_TEXT,"My Account")

    def open(self):
        self.browser.get(self.url)
    
    def login(self, email_address, password):
        self.browser.execute_script('$("#myModal2").modal("show")')
        enter_email=self.browser.find_element(*self.email_input)
        enter_email.send_keys(Keys.CONTROL + 'a')
        enter_email.send_keys(email_address)
        self.browser.find_element(*self.password_input).send_keys(password)
        self.browser.find_element(*self.login_button).click()             
        time.sleep(3)            
        self.browser.execute_script('$("#btnFetch").trigger("click")')  
    
    def retrieve_success_message(self):
        return self.browser.find_element(*self.my_acc).is_displayed()

    def retrieve_validation_error_message(self):
        return self.retrieve_element_text("Invalid Credentials",self.no_product_message_xpath)