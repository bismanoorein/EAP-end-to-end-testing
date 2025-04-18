import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException,ElementClickInterceptedException
from pages.general_locators import General_Locators
from pages import basepage


class LoginPage_Mobile(basepage.BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(self.browser, 10)      
        self.locators_mob = General_Locators
        
   
    
    def login(self, email_address, password):               
        self.open_page("login")
        time.sleep(3)
        self.login_with_email()
        self.enter_email(email_address)
        self.enter_password(password)
        self.Click_login_button()                
        time.sleep(3)                 
        try:
            my_name=self.wait_for_element(self.locators_mob.my_name).text
            print(my_name)
            time.sleep(2)          
        except NoSuchElementException:
            print(" User not Logged in")
        except ElementClickInterceptedException:
            print(" User has notified by pop-up")   

    def login_with_email(self):
        continue_with_email=self.wait_for_element(self.locators_mob.continue_with_email)    
        self.browser.execute_script('arguments[0].click()',continue_with_email)         

    def enter_email(self,email):
        # enter  email ID, password and confirm password
        self.type(self.locators_mob.email,Keys.CONTROL+'a')
        self.type(self.locators_mob.email,email) 

    def enter_password(self,password):     
        self.type(self.locators_mob.password,Keys.CONTROL+'a')
        self.type(self.locators_mob.password,password)    

    def Click_login_button(self):
        self.browser.execute_script('$("#btn-login").trigger("click")')  


   





