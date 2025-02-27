import random
import time
import pytest
from pages.PostFreeAd.amenities_tab import Amenities
from pages.PostFreeAd.description_tab import Description
from pages.PostFreeAd.document_tab import Documents
from pages.PostFreeAd.eap_package_tab import EapPackage
from pages.PostFreeAd.listing_tab import Listing
from pages.PostFreeAd.location_tab import Location
from pages.PostFreeAd.media_tab import Media
from pages.PostFreeAd.preview_page import PreviewPage
from pages.PostFreeAd.yield_tab import Yield
from pages.basepage import BasePage
from pages.login_page import LoginPage
from pages.sign_agreement import SIGNAGREEMENTPAGE
from tests.conftest import test_data
from tests.driverbasetest import BaseTest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class  Test_Add_Prop(BaseTest):
    
  
    def test_add_property_residential_for_normal_user(self,test_data):         
        
        wait = WebDriverWait(self.browser, 10)   
         # Login
        latest_valid_login = test_data['valid_logindetails'][-1]
        login_page = LoginPage(self.browser)
        login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
        
        # Ensure login was successful
        #wait.until(EC.url_contains("Estate"))
        assert login_page.retrieve_success_message(), "Login failed!"
        
        assert login_page.retrieve_success_message()

        # go to postfree ad page and open the form
        base_page=BasePage(self.browser)
        base_page.open_add_property_page()


        
        # assert location tab loaded
        location=Location(self.browser)
        assert location.is_loaded(), "Failed to load Location Tab!"
        location.accept_cookies() 
        location.fill_location_details(test_data['profile_details'])
        location.set_map_location('29.334485587606', '76.940034751542')

        # Navigate to Description Tab
        location.go_to_tab("description-tab")
        description = Description(self.browser)
        assert description.is_loaded(), "Failed to load Description Tab!"
        random_title = description.fill_property_description(test_data['property_details'][0])

        # Navigate to Listing Tab
        description.go_to_tab("listing-tab")
        listing = Listing(self.browser)
        assert listing.is_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_details()

        # Navigate to Media Tab
        listing.go_to_tab("media-tab")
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


        # Handle Profile Completion & Agreement
        if preview.requires_profile_completion():
            print("User profile is not complete")
        else:
            preview.open_sign_agreement()
            sign_agreement = SIGNAGREEMENTPAGE(self.browser)
            sign_agreement.sign_agremnt()

     # Test Agent property Flow
    def test_add_property_residential_for_AGENT(self,test_data):         
        
        wait = WebDriverWait(self.browser, 10)   
         # Login
        latest_valid_login = test_data['valid_agent_logindetails'][-1]
        login_page = LoginPage(self.browser)
        login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
        
        # Ensure login was successful
        #wait.until(EC.url_contains("Estate"))
        assert login_page.retrieve_success_message(), "Login failed!"
        
        assert login_page.retrieve_success_message()

        # go to postfree ad page and open the form
        base_page=BasePage(self.browser)
        base_page.open_add_property_page()


        
        # assert location tab loaded
        location=Location(self.browser)
        assert location.is_loaded(), "Failed to load Location Tab!"
        location.accept_cookies() 
        location.fill_location_details(test_data['profile_details'])
        location.set_map_location('29.334485587606', '76.940034751542')

        # Navigate to Description Tab
        location.go_to_tab("description-tab")
        description = Description(self.browser)
        assert description.is_loaded(), "Failed to load Description Tab!"
        description.accept_i_am_agent()
        random_title = description.fill_property_description(test_data['property_details'][0])

        # Navigate to Listing Tab
        description.go_to_tab("listing-tab")
        listing = Listing(self.browser)
        assert listing.is_loaded(), "Failed to load Listing Tab!"
        
        listing.fill_listing_details()

        # Navigate to Media Tab
        listing.go_to_tab("media-tab")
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
             
        try:
            preview.submit_property() 
            time.sleep(2)
            preview.assert_submit_successfully() 
        except Exception as e:  
            print(f"Profile is incomplete: {e}") 
            preview.go_to_profile()

            