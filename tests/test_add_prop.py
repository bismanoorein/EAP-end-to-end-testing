import time
import pytest
from pages.PostFreeAd.description_tab import Description
from pages.PostFreeAd.location_tab import Location
from pages.basepage import BasePage
from pages.login_page import LoginPage
from tests.conftest import test_data
from tests.driverbasetest import BaseTest

@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class  Test_Add_Prop(BaseTest):
    def test_add_property_residential_for_normal_user(self,test_data):
        # latest_valid_login = test_data['valid_logindetails'][-1]
        # email_address = latest_valid_login['email_address']
        # password = latest_valid_login['password']       
        # Perform login
        email_address = 'bisma.test+user26@gmail.com'
        password ='Test123@'    
        login = LoginPage(self.browser)
        login.login(email_address,password)
        time.sleep(3)
        assert login.retrieve_success_message()

        # go to postfree ad page and open the form
        basepage=BasePage(self.browser)
        base_url=self.browser.current_url
        add_prop_url=base_url+'property-add/bG9jYXRpb24tdGFi'
        basepage.go_to_url(add_prop_url)
        # assert location tab loaded
        location=Location(self.browser)
        success_message=location.get_tab_confirmation_message(location.locators.success_message_location)       
        assert success_message == "Property Location", "Navigation failed!"

        # Acceopt cookies
        location.accept_cookies()    
        # go to location tab
       
        location.prop_type("Residential")
        for address in test_data['profile_details']:
                country_name=address['country_name']
                state_name=address['state_name']
                city_name=address['city_name']
                flat_num=address['flat_num']
                street=address['street']
                zipcode=address['zipcode']
        location.set_country(country_name)
        time.sleep(2)  
        location.set_state(state_name)
        time.sleep(2)  
        location.set_city(city_name) 
        location.set_flatnum(flat_num) 
        location.set_street(street)
        location.set_zipcode(zipcode)
        location.setlocation('29.334485587606','76.940034751542')
       

        #go to description tab
        basepage.run_jquery("getDynamicSection('description-tab','')")

        # Assert dexcription tab
        description= Description(self.browser)
        success_message = description.get_tab_confirmation_message(description.locators.success_message_description)        
        assert success_message == "Property Description", "Navigation failed!"
        
        
        description.check_agency_box()
        description.set_property_title(test_data['property_details']['title'])
        description.enter_property_description(test_data['property_details']['description'])
        description.select_propery_status('New')
        description.select_freehold()
        description.enter_price_details(test_data['property_details']['asking_price'])
        description.enter_minimu_price(test_data['property_details']['minimum_price'])
        description.select_exclusive()
        description.auto_accept_offer()
        description.accept_less_than_min_offer()

