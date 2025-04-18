import datetime
import time
from pages.basepage import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from pages.general_locators import General_Locators


class RegisterMobile(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators_mob=General_Locators()
        self.wait = WebDriverWait(self.browser, 10)


    def open_signup_form(self):
        #self.run_jquery('$("#register-form").show();')   
        self.run_jquery('showRegisterForm();')   
        #self.run_jquery('$("#register-form").trigger("click");')

    def submit_signup_form(self,email,password):
        self.enter_user_name()
        self.enter_email(email)
        self.enter_password(password)    
        self.accept_terms()
        self.click_register_button()
        

    def enter_user_name(self):    
        # enter user firstname and last name  
        self.type(self.locators_mob.first_name_mob,Keys.CONTROL+'a')
        self.type(self.locators_mob.first_name_mob,"EAPUSER") 
        self.type(self.locators_mob.last_name_mob,Keys.CONTROL+'a') 
        dt=datetime.datetime.now()
        lastname=dt.strftime("%B")
        self.type(self.locators_mob.last_name_mob,lastname)                 
        
    def enter_email(self,email):
        # enter  email ID, password and confirm password
        self.type(self.locators_mob.email_mob,Keys.CONTROL+'a')
        self.type(self.locators_mob.email_mob,email) 

    def enter_password(self,password):     
        self.type(self.locators_mob.password_mob,Keys.CONTROL+'a')
        self.type(self.locators_mob.password_mob,password)    

    def accept_terms(self):     # accept terms and conditions    
        terms=self.wait_for_element(self.locators_mob.terms_mob)
        self.browser.execute_script('arguments[0].click()',terms)

    def select_agent(self):
        # check if user is external agent
        agent=self.wait_for_element(self.locators_mob.agent_mob)
        self.browser.execute_script('arguments[0].click()',agent)
        #self.click(self.locators_mob.agent_mob)

        
    def set_flag(self):    
        auto=self.wait(self.locators_mob.auto_flag)
        self.run_jquery("arguments[0].setAttribute('value', 'YES')", auto)
    
    def click_register_button(self):              
        # Click signup button to submit form          
        register_button=self.wait_for_element(self.locators_mob.register_button)
        self.browser.execute_script('arguments[0].click()',register_button)

         
        
    def assert_otp_screen(self):
       email_registered= self.wait_for_element(self.locators_mob.otp_screen)
       textmsg=email_registered.text    
       print("You have received OTP on  :", textmsg) 
       time.sleep(2)        
       assert email_registered.is_displayed() 

    def accept_agency(self):
        agency_checkbox=self.wait_for_element(self.locators_mob.accept_agency_checkbox)
        self.browser.execute_script('arguments[0].click()',agency_checkbox)

    