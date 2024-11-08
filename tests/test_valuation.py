import time
from turtle import bye
import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from pages.add_property import AddPropertyPage
from pages.add_property_using_json import AddPropertyJsonPage
from pages.login_page import LoginPage
from pages.my_properties import MyPropertiesPage
from pages.profile_page import ProfilePage
from tests.driverbasetest import BaseTest

@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class TestValuation(BaseTest):
    # Test valuation with registered account
    @pytest.mark.order(10)
    def test_valuation_with_registered_account(self,test_data):   
        latest_valid_login = test_data['valid_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']      
       
        # Perform login
        login = LoginPage(self.browser)
        login.login(email_address, password)
        time.sleep(5)  # Assuming you need a delay for the login process to complete   

        add_valuation= AddPropertyPage(self.browser)       
        #
        add_valuation.navigate_to_valuation_form()

        
        time.sleep(3)
        
        # Invoke address form json file
        for address in test_data['profile_details']:
            country_name=address['country_name']
            state_name=address['state_name']
            city_name=address['city_name']
            flat_num=address['flat_num']
            street=address['street']
            zipcode=address['zipcode']

        profile_page=ProfilePage(self.browser)
        # Location Tab
        profile_page.location_details(country_name,state_name,city_name,flat_num,street,zipcode)
        time.sleep(3) 
        add_valuation.accept_cookies()
         # Save lat and long for the location
        add_valuation.setlocation('29.334485587606','76.940034751542')

        # navigate to Description Tab
        add_valuation.save_and_next()
        time.sleep(5)        
               
        add_valuation.valuation_description()
        time.sleep(3)    

        # navigate to Listing Tab
        add_valuation.navigate_to_listing()
        time.sleep(3) 
        add_valuation.listing_tab()

        #navigate to media tab
        add_valuation.navigate_to_media()
        time.sleep(3)
        add_valuation.media_tab()
        time.sleep(5)
        
        add_valuation.assert_image()
        time.sleep(5)

        #navigate to amenities tab
        add_valuation.navigate_to_amenities()
        time.sleep(3)
        add_valuation.amenities_tab()
        time.sleep(3)

    def test_valuation_with_non_registered_account(self,test_data): 
        name = 'Automatated valuation'
        email_address = 'bisma.test+automated@gmail.com'
             
       
        # Perform login
        add_valuation= AddPropertyPage(self.browser)  
        add_valuation.navigate_to_valuation_form()
        add_valuation.free_property_valuation() 
        
        #add_valuation.free_property_valuation()
        time.sleep(2)  # Assuming you need a delay for the login process to complete 
           
        #

        
        time.sleep(3)
        
        # Invoke address form json file
        for address in test_data['profile_details']:
            country_name=address['country_name']
            state_name=address['state_name']
            city_name=address['city_name']
            flat_num=address['flat_num']
            street=address['street']
            zipcode=address['zipcode']

        profile_page=ProfilePage(self.browser)
        # Location Tab
        profile_page.location_details(country_name,state_name,city_name,flat_num,street,zipcode)
        time.sleep(3) 
        add_valuation.accept_cookies()
         # Save lat and long for the location
        add_valuation.setlocation('29.334485587606','76.940034751542')

        # navigate to Description Tab
        add_valuation.save_and_next()
        time.sleep(5)        
               
        add_valuation.valuation_description()
        time.sleep(3)    

        # navigate to Listing Tab
        add_valuation.navigate_to_listing()
        time.sleep(3) 
        add_valuation.listing_tab()

        #navigate to media tab
        add_valuation.navigate_to_media()
        time.sleep(3)
        add_valuation.media_tab()
        time.sleep(5)
        
        add_valuation.assert_image()
        time.sleep(5)

        #navigate to amenities tab
        add_valuation.navigate_to_amenities()
        time.sleep(3)
        add_valuation.amenities_tab()
        time.sleep(3)    