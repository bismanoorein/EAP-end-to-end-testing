import time
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.register_page import RegisterPage
from tests.BaseTest import BaseTest


class TestProfile(BaseTest):
    
    def test_my_profile_page_for_normal_user(self,test_data):
        new_account_email=RegisterPage(self.browser)
        
        login_page = LoginPage(self.browser)

        # Login with new account email and auto-generated password
        login_page.login(test_data['loginDetails'][0]['email_address'], test_data['loginDetails'][0]['password'])
        time.sleep(3)

        # Initialize ProfilePage with test data
        profile_page = ProfilePage(self.browser, test_data)
        time.sleep(2)
            
                
        # Enter profile details using data loaded from JSON
        profile_page.input_details()      
        profile_page.select_place_of_birth(profile_page.profile_details.get("nationality", ""))
        profile_page.upload_files(profile_page.profile_details.get("id_proof", ""), profile_page.profile_details.get("address_proof", ""))
        login_page.login(new_account_email,auto_password)
        time.sleep(3)

        profile_page=ProfilePage(self.browser)
        time.sleep(2)
        profile_page.open()
        
        time.sleep(3)
        
        nationality="India"
        profile_page.input_details()      
        profile_page.select_place_of_birth(nationality)

         # Upload ID proof and address proof
        profile_page.upload_files(test_data['id_proof'], test_data['address_proof'])

        profile_page.upload_files(id_proof,address_proof)
        profile_page.verify_phone_number()
        profile_page.accept_cookies()
        profile_page.location_details(country_name,state_name,city_name,flat_num,street,zipcode)
        profile_page.save_details()
        profile_page.go_to_next_page()
