import pytest
from pages.mobile.PostFreeAdMobile.amenities_tab_mob import Amenities
from pages.mobile.PostFreeAdMobile.description_tab_mob import Description
from pages.mobile.PostFreeAdMobile.document_tab_mob import Documents
from pages.mobile.PostFreeAdMobile.eap_package_tab_mob import EapPackage
from pages.mobile.PostFreeAdMobile.listing_tab_mob import Listing
from pages.mobile.PostFreeAdMobile.location_tab_mob import Location
from pages.mobile.PostFreeAdMobile.media_tab_mob import Media
from pages.mobile.PostFreeAdMobile.preview_page import PreviewPage
from pages.mobile.PostFreeAdMobile.yield_tab_mob import Yield
from pages.basepage import BasePage
from pages.mobile.login_page_mobile import LoginPage_Mobile
from tests.conftest import setup_and_teardown, test_data
from utilities.driverbasetest import BaseTest


@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class  Test_Add_Property(BaseTest):    
  
    def test_add_property_for_normal_user(self,test_data):               
         # Login
        latest_valid_login = test_data['valid_logindetails'][-1]
        login_page = LoginPage_Mobile(self.browser)
        location=Location(self.browser)
        location.accept_cookies() 
        login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
        
         
        # assert login_page.retrieve_success_message()

        # go to postfree ad page and open the form
        base_page=BasePage(self.browser)
        base_page.open_page("add-property/location")

        
        # assert location tab loaded       
        assert location.is_loaded(), "Failed to load Location Tab!"   
        location.save_property_type('Residential')    
        
        location.fill_location_details(test_data['profile_details'][-1])
        location.set_lat_long_mobile('29.334485587606', '76.940034751542')        
        location.save_location_tab_info()

        # Navigate to Description Tab
        description = Description(self.browser)
        assert description.is_loaded(), "Failed to load Description Tab!"
        random_title = description.fill_property_description(test_data['property_details'][0])        
        description.save_tab_details()

        # Navigate to Price Tab
        description.fill_price(test_data['property_details'][0])
        description.scroll_to_save_button()           
        description.save_price()
        
        
         # Navigate to Listing Tab
        listing = Listing(self.browser)
        assert listing.is_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_details()
        description.scroll_to_save_button()
        listing.save_listing()

        # navigate to Visit slot page
        listing.set_visit_property_slot()    
        listing.save_visit_slot()

         # Navigate to Media Tab
        media = Media(self.browser)
        assert media.is_loaded(), "Failed to load Media Tab!"
        media.Upload_media() 
        description.scroll_to_save_button()
        description.save_tab_details()  

         # Navigate to Amenities Tab     
        amenities = Amenities(self.browser)
        assert amenities.is_loaded(), "Failed to load Amenities Tab!"
        amenities.select_amenities()
        description.scroll_to_save_button()
        description.save_tab_details() 

         # Navigate to Yield Tab       
        yield_tab = Yield(self.browser)
        assert yield_tab.is_loaded(), "Failed to load Yield Tab!"
        yield_tab.set_yield_value()       
        description.scroll_to_save_button()
        description.save_tab_details()  

         # Navigate to Documents Tab      
        docs = Documents(self.browser)
        #assert docs.is_loaded(), "Failed to load Documents Tab!"
        docs.upload_required_documents()        
        description.save_tab_details()  

        # Navigate to EAP Package Tab
        eap_package = EapPackage(self.browser)
        assert eap_package.is_loaded(), "Failed to load EAP Package Tab!"
        eap_package.accept_terms_and_continue()
        eap_package.submit_eap()

        # Validate Property on Preview Page
        preview = PreviewPage(self.browser)
        assert preview.is_loaded(), "Failed to load Preview Page!"

        preview.submit_property()

    def test_add_property_for_agent_user(self,test_data):               
         # Login
        latest_valid_login = test_data['valid_agent_logindetails'][-1]
        login_page = LoginPage_Mobile(self.browser)
        location=Location(self.browser)
        location.accept_cookies() 
        login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
        
         
        # assert login_page.retrieve_success_message()

        # go to postfree ad page and open the form
        base_page=BasePage(self.browser)
        base_page.open_page("add-property/location")

        
        # assert location tab loaded       
        assert location.is_loaded(), "Failed to load Location Tab!"   
        location.save_property_type('Residential')    
        
        location.fill_location_details(test_data['profile_details'][-1])
        location.set_lat_long_mobile('29.334485587606', '76.940034751542')        
        location.save_location_tab_info()

        # Navigate to Description Tab
        description = Description(self.browser)
        assert description.is_loaded(), "Failed to load Description Tab!"
        random_title = description.fill_property_description(test_data['property_details'][0]) 
        description.accept_i_am_agent()       
        description.save_tab_details()

        # Navigate to Price Tab
        description.fill_price(test_data['property_details'][0])
        description.scroll_to_save_button()           
        description.save_price()
        
        
         # Navigate to Listing Tab
        listing = Listing(self.browser)
        assert listing.is_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_details()
        description.scroll_to_save_button()
        listing.save_listing()

        # navigate to Visit slot page
        listing.set_visit_property_slot()    
        listing.save_visit_slot()

         # Navigate to Media Tab
        media = Media(self.browser)
        assert media.is_loaded(), "Failed to load Media Tab!"
        media.Upload_media() 
        description.scroll_to_save_button()
        description.save_tab_details()  

         # Navigate to Amenities Tab     
        amenities = Amenities(self.browser)
        assert amenities.is_loaded(), "Failed to load Amenities Tab!"
        amenities.select_amenities()
        description.scroll_to_save_button()
        description.save_tab_details() 

         # Navigate to Yield Tab       
        yield_tab = Yield(self.browser)
        assert yield_tab.is_loaded(), "Failed to load Yield Tab!"
        yield_tab.set_yield_value()       
        description.scroll_to_save_button()
        description.save_tab_details()  

         # Navigate to Documents Tab      
        docs = Documents(self.browser)
        #assert docs.is_loaded(), "Failed to load Documents Tab!"
        docs.upload_required_documents()        
        description.save_tab_details()  

        # Navigate to EAP Package Tab
        eap_package = EapPackage(self.browser)
        assert eap_package.is_loaded(), "Failed to load EAP Package Tab!"
        eap_package.accept_terms_and_continue()
        eap_package.submit_eap()

        # Validate Property on Preview Page
        preview = PreviewPage(self.browser)
        assert preview.is_loaded(), "Failed to load Preview Page!"

        preview.submit_property()


        
   