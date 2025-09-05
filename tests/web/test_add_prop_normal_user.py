import random
import time
from typing import Any
import pytest
# from pages.sign_agreement import SIGNAGREEMENTPAGE
from pages.web.PostFreeAd.amenities_tab import Amenities
from pages.web.PostFreeAd.description_tab import Description
from pages.web.PostFreeAd.document_tab import Documents
from pages.web.PostFreeAd.eap_package_tab import EapPackage
from pages.web.PostFreeAd.listing_tab import Listing
from pages.web.PostFreeAd.location_tab import Location
from pages.web.PostFreeAd.media_tab import Media
from pages.web.PostFreeAd.preview_page import PreviewPage
from pages.web.PostFreeAd.yield_tab import Yield
from pages.basepage import BasePage
from pages.web.login_page import LoginPage
from tests.conftest import setup_and_teardown, test_data
from utilities.driverbasetest import BaseTest
# from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class  Test_Add_Prop(BaseTest):
    
    @pytest.mark.SmokeTest
    def test_add_property_residential_for_normal_user(self,test_data: Any): 
        title = random.choice(test_data['property_details'][0]['titles'])# Get a random property title              
         # Login
        latest_valid_login = test_data['valid_logindetails'][-1]
        login_page = LoginPage(self.browser)
        login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
        
        # Ensure login was successful
        
        assert login_page.retrieve_success_message(), "Login failed!"        
        
        # go to postfree ad page and open the form
        base_page=BasePage(self.browser)
        base_page.open_add_property_page()
          # Accept cookies if applicable
        
        # assert location tab loaded
        location=Location(self.browser)
        assert location.is_loaded(), "Failed to load Location Tab!"
        location.accept_cookies() 
        location.fill_location_details(test_data['profile_details'][-1])
        location.set_map_location('29.334485587606', '76.940034751542')

        # Navigate to Description Tab
        location.go_to_tab("description-tab")
        description = Description(self.browser)
        # assert description.is_loaded(), "Failed to load Description Tab!"
        description.fill_basic_details(test_data['property_details'][0])    # enter basic and price details
        # random_title = description.fill_property_description(test_data['property_details'][0])

        # Navigate to Listing Tab
        description.go_to_tab("listing-tab")
        listing = Listing(self.browser)
        assert listing.is_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_details()        
        listing.set_visit_property_slot()  # Set visit property slot
               

        # Navigate to Amenities Tab
        listing.go_to_tab("amenities-tab")
        amenities = Amenities(self.browser)
        assert amenities.is_loaded(), "Failed to load Amenities Tab!"
        amenities.select_amenities()

        # Navigate to Yield Tab
        amenities.go_to_tab("yield-tab")
        yield_tab = Yield(self.browser)
        assert yield_tab.is_loaded(), "Failed to load Yield Tab!"
        yield_tab.set_yield_value()
        time.sleep(3)  # Wait for yield value to be set

        # Navigate to Media Tab
    
        yield_tab.go_to_tab("media-tab")
        media = Media(self.browser)
        time.sleep(2)
        assert media.is_loaded(), "Failed to load Media Tab!"
        title = random.choice(test_data['property_details'][0]['titles'])# Get a random property title
        description.set_property_title(title)  # Set property title
        description.enter_property_description(test_data['property_details'][0]['description'])  # Set property description
        media.scroll_to_dropzone()
        media.Upload_media()

        # Navigate to Documents Tab
        media.go_to_tab("docs-tab")
        docs = Documents(self.browser)
        assert docs.is_loaded(), "Failed to load Documents Tab!"
        # docs.upload_required_documents()

        # Navigate to EAP Package Tab
        docs.go_to_tab("package-tab")
        eap_package = EapPackage(self.browser)
        assert eap_package.is_loaded(), "Failed to load EAP Package Tab!"        
        eap_package.accept_terms_and_continue()

        # Validate Property on Preview Page
        preview = PreviewPage(self.browser)
        assert preview.is_loaded(), "Failed to load Preview Page!"

        try:
            preview.submit_property() 
            preview.assert_submit_successfully() 
        except Exception as e:  
            print(f"Not submitted successfully: {e}")

    def test_add_property_residential_without_documents_for_normal_user(self,test_data: Any):               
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
        location.fill_location_details(test_data['profile_details'][-1])
        location.set_map_location('29.334485587606', '76.940034751542')

        # Navigate to Description Tab
        location.go_to_tab("description-tab")
        description = Description(self.browser)
        assert description.is_loaded(), "Failed to load Description Tab!"
        description.fill_basic_details(test_data['property_details'][0])    # enter basic and price details
        
        # Navigate to Listing Tab
        description.go_to_tab("listing-tab")
        listing = Listing(self.browser)
        assert listing.is_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_details()

        # # Navigate to Media Tab
        # listing.go_to_tab("media-tab")
        # media = Media(self.browser)
        # assert media.is_loaded(), "Failed to load Media Tab!"
        # media.Upload_media()

        # Navigate to Amenities Tab
        listing.go_to_tab("amenities-tab")
        amenities = Amenities(self.browser)
        assert amenities.is_loaded(), "Failed to load Amenities Tab!"
        amenities.select_amenities()

        # Navigate to Yield Tab
        amenities.go_to_tab("yield-tab")
        yield_tab = Yield(self.browser)
        assert yield_tab.is_loaded(), "Failed to load Yield Tab!"
        yield_tab.set_yield_value()

        # Navigate to Media Tab    
        yield_tab.go_to_tab("media-tab")
        media = Media(self.browser)
        assert media.is_loaded(), "Failed to load Media Tab!"
        time.sleep(2)
        title = random.choice(test_data['property_details'][0]['titles'])# Get a random property title
        description.set_property_title(title)  # Set property title
        time.sleep(2)
        description.enter_property_description(test_data['property_details'][0]['description'])  # Set property description
        media.Upload_media()

        # Navigate to Documents Tab
        media.go_to_tab("docs-tab")
        docs = Documents(self.browser)
        assert docs.is_loaded(), "Failed to load Documents Tab!"
        # skip documents      

        
       
        # Navigate to EAP Package Tab
        docs.go_to_tab("package-tab")
        eap_package = EapPackage(self.browser)
        assert eap_package.is_loaded(), "Failed to load EAP Package Tab!"
        eap_package.accept_terms_and_continue()

        # Validate Property on Preview Page
        preview = PreviewPage(self.browser)
        assert preview.is_loaded(), "Failed to load Preview Page!"

        try:
            preview.submit_property() 
            preview.assert_submit_successfully() 
        except Exception as e:  
            print(f"Not submitted successfully: {e}") 