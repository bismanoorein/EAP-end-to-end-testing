import time
import pytest
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.register_page import RegisterPage
from pages.sign_agreement import SIGNAGREEMENTPAGE
from tests.driverbasetest import BaseTest
from tests.conftest import setup_and_teardown
from pages.login_page import LoginPage
from selenium.common.exceptions import ElementNotInteractableException
@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class TestProfile(BaseTest):  
     @pytest.mark.order(8)     
     def test_profile_page_for_normal_user(self,test_data):   
        latest_valid_login = test_data['valid_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']      
       
        # Perform login
        login = LoginPage(self.browser)
        login.login(email_address, password)
        time.sleep(5)  # Assuming you need a delay for the login process to complete   
        profile_page = ProfilePage(self.browser)
        profile_page.handle_pop_up()

        browser=self.browser
        url=browser.current_url
        profile_url = url + "profile"
           
        for test_profile in test_data['profile_details']:             
             profile_page.navigates_to_profile(profile_url)
             id_file=test_profile['id_proof']
             address_proof_file=test_profile['address_proof']
             country=test_profile['country_name']
             state=test_profile['state_name']
             city=test_profile['city_name']
             flat=test_profile['flat_num']
             street=test_profile['street']
             zip=test_profile['zipcode']
             nationality=test_profile['nationality']
                     
        # Enter profile details using data loaded from JSON
        time.sleep(3)
        
        profile_page.input_details()  
        profile_page.verify_phone_number()    # Enter phone number and verify
        profile_page.select_place_of_birth(nationality) #Add nationality
        time.sleep(3)
        profile_page.accept_cookies() 
        profile_page.upload_files(id_file,address_proof_file)  #upload address and Id proof       
        profile_page.location_details(country,state,city,flat,street,zip)
        time.sleep(3)  # wait to enter address
        profile_page.save_details()
        time.sleep(3)
        profile_page.pop_up_ok()       
        profile_page.go_to_next_page()        
        

     @pytest.mark.order(9)
     def test_profile_page_for_agent_user(self,test_data):   
        latest_valid_login = test_data['valid_agent_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']          
             
        # Perform login
        login = LoginPage(self.browser)
        login.login(email_address, password)
        time.sleep(5)  # Assuming you need a delay for the login process to complete   
        browser=self.browser
        url=browser.current_url
        profile_url = url + "profile"
           
        for test_profile in test_data['profile_details']:             
             profile_page = ProfilePage(self.browser)
             profile_page.navigates_to_profile(profile_url)
             id_file=test_profile['id_proof']
             address_proof_file=test_profile['address_proof']
             country=test_profile['country_name']
             state=test_profile['state_name']
             city=test_profile['city_name']
             flat=test_profile['flat_num']
             street=test_profile['street']
             zip=test_profile['zipcode']
             nationality=test_profile['nationality']
                     
        # Enter profile details using data loaded from JSON
        time.sleep(3)  
          
        tab=profile_page.check_tab()

        if tab.find('Basic Details') !=-1:
           profile_page.accept_cookies() 
           profile_page.input_details()  
           profile_page.verify_phone_number()    # Enter phone number and verify
           profile_page.select_place_of_birth(nationality) #Add nationality
           time.sleep(3)
          
           profile_page.upload_files(id_file,address_proof_file)  #upload address and Id proof 
           time.sleep(2)
           profile_page.company_details()
           time.sleep(2)      
           profile_page.location_details(country,state,city,flat,street,zip)
    
           
           time.sleep(3)  # wait to enter address
           
           profile_page.save_details()
           time.sleep(3)
           profile_page.pop_up_ok()       
           try:
               profile_page.go_to_next_page()
           except ElementNotInteractableException:
               print("You are on next tab")

           time.sleep(2)
           profile_page.initiate_verification()    
           profile_page.pop_up_ok() 
           profile_page.navigate_to_agreement()
           
        if tab.find('identity Verification'):
           print(" Basic Details has been submitted by User")
           profile_page.initiate_verification()           
           profile_page.navigate_to_agreement()
           window_handles = profile_page.browser.window_handles
           profile_page.browser.switch_to.window(window_handles[1])
           sign_agreement=SIGNAGREEMENTPAGE(self)
           sign_agreement.sign_agrmnt()


     def test_delete_user_agent_profile(self,test_data):
         latest_valid_login = test_data['valid_agent_logindetails'][-1]
         email_address = latest_valid_login['email_address']
         password = latest_valid_login['password'] 
         agent_account=True         
               
         # Perform login
         
         login = LoginPage(self.browser)
         login.login(email_address, password)
         time.sleep(5)  # Assuming you need a delay for the login process to complete 
         
         login_confirm=login.retrieve_success_message()

         if login_confirm:
            browser=self.browser
            url=browser.current_url
            profile_url = url + "del/user/profile"
            delete_profile=ProfilePage(self.browser)
            delete_profile.navigates_to_profile(profile_url)
            delete_profile.delete_profile(password)
            time.sleep(2)            
            delete_profile.delete_test_json_user(email_address,password,agent_account)   
                             
         else: 
             print("User Not logged in due to validation error. Please check output")

        
       
     def test_delete_data(self,test_data):
        latest_valid_login = test_data['valid_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password'] 
        agent_account=False       
        login = LoginPage(self.browser)
        login.login(email_address, password)
        time.sleep(5)  
        delete_profile=ProfilePage(self.browser)
        
        delete_profile.delete_profile(password)
        delete_profile.delete_test_json_user(email_address,password,agent_account)   
        