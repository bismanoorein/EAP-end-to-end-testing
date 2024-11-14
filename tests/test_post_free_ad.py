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
class TestPostFreeAdONEAP(BaseTest):
    # Test add property flow for Normal User
    @pytest.mark.order(10)
    def test_add_property_for_normal_user(self,test_data):   
        latest_valid_login = test_data['valid_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']      
       
        # Perform login
        login = LoginPage(self.browser)
        login.login(email_address, password)
        time.sleep(5)  # Assuming you need a delay for the login process to complete   

        add_prop_residential= AddPropertyPage(self.browser)
        add_prop_residential.navigate_to_post_free_add_form()   

        time.sleep(5)

        add_prop_residential.accept_cookies()
        time.sleep(3)
        
        add_prop_residential.prop_type()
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
         # Save lat and long for the location
        add_prop_residential.setlocation('29.334485587606','76.940034751542')

        # navigate to Description Tab
        add_prop_residential.save_and_next()
        time.sleep(5)        
        add_prop_residential.name_title_of_property()
        time.sleep(2)
        add_prop_residential.add_description_tab_details()
        time.sleep(3)    

        # navigate to Listing Tab
        add_prop_residential.navigate_to_listing()
        time.sleep(3) 
        add_prop_residential.listing_tab()

        #navigate to media tab
        add_prop_residential.navigate_to_media()
        time.sleep(3)
        add_prop_residential.media_tab()
        time.sleep(5)
        
        add_prop_residential.assert_image()
        time.sleep(5)

        #navigate to amenities tab
        add_prop_residential.navigate_to_amenities()
        time.sleep(3)
        add_prop_residential.amenities_tab()
        time.sleep(3)

        #navigate to docs tab
        add_prop_residential.navigate_to_docs()
        time.sleep(3)
        add_prop_residential.docs_tab_land()
        add_prop_residential.assert_doc()
        time.sleep(5)
        
        add_prop_residential.docs_tab_env()
    
        add_prop_residential.assert_doc()
        time.sleep(5)
        add_prop_residential.docs_tab_local()
        
        add_prop_residential.assert_doc()
        time.sleep(5)
        add_prop_residential.navigate_to_package()
        time.sleep(3)
        add_prop_residential.package_tab()
        time.sleep(2)
        add_prop_residential.navigate_to_preview()
        time.sleep(5)
        add_prop_residential.assert_preview_page()
        


    # Test add property flow for EXTERNAL AGENT
    @pytest.mark.order(11)
    def test_add_property_by_agent(self,test_data):
        login_page = LoginPage(self.browser)
       
        time.sleep(5)
        self.browser.execute_script('$("#myModal2").modal("show")')
        
        # Enter email and password        
        email="bisma.noorein+agent@digitsc.in"
        password = "Test123@@"
        login_page.login(email, password)
        time.sleep(5)    
        add_prop=AddPropertyPage(self.browser)
        add_prop_residential= AddPropertyJsonPage(self.browser)
        add_prop.navigate_to_post_free_add_form()   

        time.sleep(5)

        add_prop_residential.accept_cookies()
        time.sleep(2)

        add_prop_residential.prop_type()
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
        # save lat and long for the location
        add_prop_residential.setlocation('29.334485587606','76.940034751542')
        

        # navigate to Description Tab
        add_prop_residential.save_and_next()
        time.sleep(5)
        add_prop_residential.accept_i_am_agent()

        for Property_detail in test_data['property_details']:
            add_prop_residential.name_title_of_property(Property_detail)
            time.sleep(2)
            add_prop_residential.add_description_tab_details(Property_detail)
            time.sleep(3)    

            # navigate to Listing Tab
            add_prop_residential.navigate_to_listing()
            time.sleep(3) 
            add_prop_residential.listing_tab(Property_detail)

            #navigate to media tab
            add_prop_residential.navigate_to_media()
            time.sleep(3)
            add_prop_residential.media_tab()
        
            add_prop_residential.assert_image()
            time.sleep(5)

            #navigate to amenities tab
            add_prop_residential.navigate_to_amenities()
            time.sleep(5)
            add_prop_residential.amenities_tab(Property_detail)
            time.sleep(3)            

            add_prop_residential.navigate_to_yield()
            time.sleep(2)
           
            add_prop_residential.yield_tab(Property_detail)
            time.sleep(5)
        
            add_prop_residential.navigate_to_package()
            time.sleep(3)
            add_prop_residential.package_tab(Property_detail)
            time.sleep(2)
            add_prop_residential.navigate_to_preview()
            time.sleep(5)
            preview_msg=add_prop_residential.assert_preview_page()
            if preview_msg.find('complete profile') !=-1:
                print("User profile is not complete")
            else:
                add_prop_residential.submit_property() 
                time.sleep(2)
                add_prop_residential.assert_submit_successfully  

        
    @pytest.mark.order(12)
    def test_location_tab_with_valid_fields(self,test_data):
        latest_valid_login = test_data['valid_logindetails'][-1]
        email_address = latest_valid_login['email_address']
        password = latest_valid_login['password']      
       
        # Perform login
        login = LoginPage(self.browser)
        login.login(email_address, password)
        time.sleep(5)  # Assuming you need a delay for the login process to complete   

        add_prop_residential= AddPropertyPage(self.browser)
        add_prop_residential.navigate_to_post_free_add_form() 

        time.sleep(3)

        add_prop_residential.accept_cookies()

        add_prop_residential.prop_type()

        country_name="India" 
        state_name="Haryana"
        city_name="Panipat"
        flat_num="56"
        street="ModelTown"
        zipcode="132103"
        profile_page=ProfilePage(self.browser)

        # Location Tab
        profile_page.location_details(country_name,state_name,city_name,flat_num,street,zipcode)
        time.sleep(3) 
        add_prop_residential.setlocation('29.334485587606','76.940034751542')

        # navigate to Description Tab
        add_prop_residential.save_and_next()
        time.sleep(5)
        
    @pytest.mark.order(13)    
    def test_edit_drafted_property(self,test_data):
        login_page = LoginPage(self.browser)
       
        time.sleep(5)
        self.browser.execute_script('$("#myModal2").modal("show")')
        
        # Enter email and password        
        email="Bisma.Noorein+agent@digitsc.in"
        password = "Test123@"
        login_page.login(email, password)
        
        time.sleep(5)  # Assuming you need a delay for the login process to complete   
        draft_prop=MyPropertiesPage(self.browser)
        add_prop_residential=AddPropertyJsonPage(self.browser)       
        

        browser=self.browser
        url=browser.current_url
        draft_url = url + "properties/draft"
        draft_prop.navigates_to_draft(draft_url)
        time.sleep(3)
        add_prop_residential.navigate_to_yield()
        for Property_detail in test_data['property_details']:      
          add_prop_residential.yield_tab(Property_detail)
          add_prop_residential.navigate_to_package()
          add_prop_residential.package_tab(Property_detail)
          add_prop_residential.navigate_to_preview()
          
          time.sleep(5)
          preview_msg=add_prop_residential.assert_preview_page()
          if preview_msg.find('complete profile') !=-1:
               print("User profile is not complete")
          else:
               add_prop_residential.submit_property() 
               time.sleep(2)
               add_prop_residential.assert_submit_successfully  


        
        