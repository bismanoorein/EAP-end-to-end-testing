import datetime
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.browser = driver
        
    

        # Locators
        self.email_input = (By.ID, "email_login")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "btnFetch")
        self.my_acc=(By.LINK_TEXT,"My Account")
        self.invalid_message=(By.XPATH,"//p[@class='signin-form-errors']")
        self.gmail_icon=(By.XPATH,"//a[@href='https://staging.estateagentpower.com/login/google']")
        self.input_email_field=(By.ID,"identifierId")
        self.next_button=(By.XPATH,"//*[@id='identifierNext']/div/button/span")
        self.input_password_field=(By.XPATH,"")

     
    
    def login(self, email_address, password):
        time.sleep(3)
        self.browser.execute_script('$("#loginModal").modal("show")')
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
        return WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((self.invalid_message))).is_displayed()
        
    def login_with_gmail(self, email_address):  
        self.browser.execute_script('$("#myModal2").modal("show")') 
        self.browser.find_element(*self.gmail_icon).click()

