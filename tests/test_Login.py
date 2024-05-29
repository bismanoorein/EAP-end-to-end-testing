import time
import pytest
from tests.BaseTest import BaseTest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
import requests
from utilities.ExcelUtils import ExcelUtils

    
class TestLogin(BaseTest):

    @pytest.mark.parametrize("email_address,password",ExcelUtils.get_data_from_excel(r"C:\\Users\\dell\\VSCode\\eap-tests\\ExcelFiles\\testdata.xlsx", "LoginTest"))
    def test_login_with_valid_credentials(self,email_address,password):
        login_page = LoginPage(self.browser)
        #login_page.open()          
        login_page.login(email_address,password)
        time.sleep(5)
        
        # Wait for the next page to load (adjust the timeout as needed)
        time.sleep(5)   
        assert self.browser.find_element(By.LINK_TEXT, "My Account").is_displayed()




    def test_successful_login(self):
        login_page = LoginPage(self.browser)
        login_page.open()
        time.sleep(5)
        self.browser.execute_script('$("#myModal2").modal("show")')        
        email = "bisma.test@gmail.com",
        password = "Test123@"        
        login_page.login(email, password)        
        login_page.retrieve_success_message
    
    def test_unsuccessful_login(self):  
        login_page = LoginPage(self.browser)
        login_page.open()
        time.sleep(5)
        self.browser.execute_script('$("#myModal2").modal("show")')        
        email = "bisma.tes@gmail.com"
        password = "Test123"        
        login_page.login(email, password)
        login_page.retrieve_validation_error_message()

    

  