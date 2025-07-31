import time
import pytest
from pages.basepage import BasePage
from pages.web.register_page import RegisterPage
from utilities.driverbasetest import BaseTest
from utilities.util import generate_email_with_time_stamp
from selenium.webdriver.common.by import By


class TestAuserRegistration(BaseTest):
    
    @pytest.mark.SmokeTest
    def test_register_as_referral(self):
        
        signup=RegisterPage(self.browser)
        signup.go_to_referral_page()
        new_email=generate_email_with_time_stamp()
        parts = new_email.split('@')    
                    
        base_email = parts[0]  # The part before '+'
            # Check if the second part contains numbers
        new_email = f"{base_email}+referral@gmail.com"
        password='Auto123@'      
        signup.signup_form_referral(new_email,password)            
        time.sleep(2)       
        
    @pytest.mark.SmokeTest
    def test_auser_register_with_empty_field(self):
        self.browser.refresh() 
        signup=RegisterPage(self.browser)
        signup.go_to_referral_page()  
        #self.browser.execute_script('$("#signupModal").modal("show")')       
        self.browser.execute_script('$("#btn-register").trigger("click")')
        time.sleep(3)
        assert self.browser.find_element(By.ID, "fname-error").is_displayed
        assert self.browser.find_element(By.ID, "lname-error").is_displayed
        assert self.browser.find_element(By.ID, "email-error").is_displayed
        assert self.browser.find_element(By.ID, "password-error").is_displayed
        assert self.browser.find_element(By.ID, "password_confirmation-error").is_displayed
        assert self.browser.find_element(By.ID, "check-error").is_displayed