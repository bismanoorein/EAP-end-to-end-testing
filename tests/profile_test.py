import time
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.register_page import RegisterPage
from tests.BaseTest import BaseTest


class TestProfile(BaseTest):
    
    def test_my_profile_page_for_normal_user(self):
        new_account_email=RegisterPage(self.browser)
        print(new_account_email)
        login_page = LoginPage(self.browser)
        login_page.open()
        time.sleep(5)
        self.browser.execute_script('$("#myModal2").modal("show")')
        
        # Enter email and password   
        
        #email="bisma.test@gmail.com"
        #password = "Test123@"
        auto_password="Auto123@"
        login_page.login(new_account_email,auto_password)
        time.sleep(3)

        profile_page=ProfilePage(self.browser)
        time.sleep(2)
        profile_page.open()
        
        time.sleep(3)
        # Enter profile details
        id_proof="D:\Digitsc\download.jpg"
        address_proof="D:\Digitsc\download.jpg"
        country_name="India"
        state_name="Haryana"
        city_name="Panipat"
        flat_num="56"
        street="ModelTown"
        zipcode="132103"
        nationality="India"
        profile_page.input_details()      
        profile_page.select_place_of_birth(nationality)
        profile_page.upload_files(id_proof,address_proof)
        profile_page.verify_phone_number()
        profile_page.accept_cookies()
        profile_page.location_details(country_name,state_name,city_name,flat_num,street,zipcode)
        profile_page.save_details()
        profile_page.go_to_next_page()
