import time
import pytest
from tests.driverbasetest import BaseTest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from tests.conftest import test_data


#@pytest.mark.usefixtures("setup_and_teardown", "test_data")      
class TestLogin(BaseTest):
    @pytest.mark.order(4)
    @pytest.mark.usefixtures("setup_and_teardown", "test_data")  
   
    def test_successful_login(self, test_data):       
        for test_case in test_data['valid_logindetails']:
            email_address = test_case['email_address']
            password = test_case['password']
        login_page = LoginPage(self.browser)
        time.sleep(5)            
        login_page.login(email_address,password)        
        login_page.retrieve_success_message
        
    @pytest.mark.order(5)
    def test_unsuccessful_login(self,test_data):  
       # login_page = LoginPage(self.browser)
        for test_case in test_data['invalid_logindetails']:
            email_address = test_case['email_address']
            password = test_case['password']
        login_page = LoginPage(self.browser)
        time.sleep(5)                 
        login_page.login(email_address, password)
        time.sleep(2)
        login_page.retrieve_validation_error_message()

    @pytest.mark.order(6)
    def login_with_gmail(self):
        login_page = LoginPage(self.browser)
        time.sleep(5)       
        email_address= "sellertest29@gmail.com"    
            
        login_page.login_with_gmail(email_address)
        time.sleep(2)
        login_page.retrieve_success_message

    @pytest.mark.order(7)    
    def test_successful_login_referral(self, test_data):       
        for test_case in test_data['valid_referral_logindetails']:
            email_address = test_case['email_address']
            password = test_case['password']
        login_page = LoginPage(self.browser)
        time.sleep(5)            
        login_page.login_referral(email_address,password)     
        time.sleep(3)   
        
    

  