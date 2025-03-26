import random
import time
import pytest
from pages.PostFreeAdMobile.amenities_tab_mob import Amenities
from pages.PostFreeAdMobile.description_tab_mob import Description
from pages.PostFreeAdMobile.document_tab_mob import Documents
from pages.PostFreeAdMobile.eap_package_tab_mob import EapPackage
from pages.PostFreeAdMobile.listing_tab_mob import Listing
from pages.PostFreeAdMobile.location_tab_mob import Location
from pages.PostFreeAdMobile.media_tab_mob import Media
from pages.PostFreeAdMobile.preview_page import PreviewPage
from pages.PostFreeAdMobile.yield_tab import Yield
from pages.basepage import BasePage
from pages.login_page import LoginPage
from pages.sign_agreement import SIGNAGREEMENTPAGE
from tests.conftest import test_data
from tests.driverbasetest import BaseTest
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class  Test_Add_Prop(BaseTest):
    
  
    def test_add_property_for_normal_user(self,test_data):               
         # Login
        latest_valid_login = test_data['valid_logindetails'][-1]
        login_page = LoginPage(self.browser)
        location=Location(self.browser)
        location.accept_cookies() 
        login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
        
        # Ensure login was successful
        #wait.until(EC.url_contains("Estate"))
        # assert login_page.retrieve_success_message(), "Login failed!"        
        # assert login_page.retrieve_success_message()

        # go to postfree ad page and open the form
        base_page=BasePage(self.browser)
        base_page.open_add_property_page()


        
        # assert location tab loaded       
        assert location.is_loaded(), "Failed to load Location Tab!"   
        location.save_property_type('Residential')    
        
        location.fill_location_details(test_data['profile_details'][-1])
        location.set_lat_long_mobile('29.334485587606', '76.940034751542')

        # Navigate to Description Tab
        location.save_location_tab_info()
        description = Description(self.browser)
        assert description.is_loaded(), "Failed to load Description Tab!"
        random_title = description.fill_property_description(test_data['property_details'][0])        
        description.save_tab_details()
        description.fill_price(test_data['property_details'][0])
        breakpoint()
        description.scroll_to_save_button()

        # Navigate to Listing Tab
        
        description.save_tab_details()
        listing = Listing(self.browser)
        assert listing.is_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_details()
        description.save_tab_details()
        # navigate to Visit slot page
        listing.set_visit_property_slot()
        

        # Navigate to Media Tab
        description.save_tab_details()
        media = Media(self.browser)
        assert media.is_loaded(), "Failed to load Media Tab!"
        media.Upload_media()

        # Navigate to Amenities Tab
        media.go_to_tab("amenities-tab")
        amenities = Amenities(self.browser)
        assert amenities.is_loaded(), "Failed to load Amenities Tab!"
        amenities.select_amenities()

        # Navigate to Yield Tab
        amenities.go_to_tab("yield-tab")
        yield_tab = Yield(self.browser)
        assert yield_tab.is_loaded(), "Failed to load Yield Tab!"
        yield_tab.set_yield_value()

        # Navigate to Documents Tab
        yield_tab.go_to_tab("docs-tab")
        docs = Documents(self.browser)
        assert docs.is_loaded(), "Failed to load Documents Tab!"
        docs.upload_required_documents()

        # Navigate to EAP Package Tab
        docs.go_to_tab("package-tab")
        eap_package = EapPackage(self.browser)
        assert eap_package.is_loaded(), "Failed to load EAP Package Tab!"
        eap_package.accept_terms_and_continue()

        # Validate Property on Preview Page
        preview = PreviewPage(self.browser)
        assert preview.is_loaded(random_title), "Failed to load Preview Page!"


        
   