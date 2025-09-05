import time
import pytest
# from utilities.driverbasetest import BaseTest
from selenium.webdriver.common.by import By
from pages.web.login_page import LoginPage
from tests.conftest import setup_and_teardown, test_data


@pytest.mark.usefixtures("setup_and_teardown", "test_data")      
class TestLogin():
    @pytest.mark.SmokeTest 
    def test_successful_login(self, test_data):       
        latest_valid_login = test_data['valid_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']
        login_page = LoginPage(self.browser)       
        time.sleep(5)                         
        login_page.login(email_address,password)        
        login_page.retrieve_success_message
        
    
    def test_unsuccessful_login(self,test_data):  
       # login_page = LoginPage(self.browser)
        latest_valid_login = test_data['invalid_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']
        login_page = LoginPage(self.browser)
        time.sleep(5)                 
        login_page.login(email_address, password)
        time.sleep(2)
        login_page.retrieve_validation_error_message()

   
    def login_with_gmail(self):
        login_page = LoginPage(self.browser)
        time.sleep(5)       
        email_address= "sellertest29@gmail.com"    
            
        login_page.login_with_gmail(email_address)
        time.sleep(2)
        login_page.retrieve_success_message

     
    def test_successful_login_referral(self, test_data):       
        latest_valid_login = test_data['valid_referral_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']   
            
        login_page = LoginPage(self.browser)
        time.sleep(5)            
        login_page.login_referral(email_address,password)     
        time.sleep(3)   
        
    

  