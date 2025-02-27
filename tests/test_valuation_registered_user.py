import time
import pytest
from pages.PostFreeAd.add_property import AddPropertyPage
from pages.PostFreeAd.amenities_tab import Amenities
from pages.PostFreeAd.description_tab import Description
from pages.PostFreeAd.listing_tab import Listing
from pages.PostFreeAd.location_tab import Location
from pages.PostFreeAd.media_tab import Media
from pages.PostFreeAd.valuation_page import Valuation
from pages.basepage import BasePage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from tests.driverbasetest import BaseTest
from selenium.webdriver.support.ui import WebDriverWait

@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class TestValuation(BaseTest):
    
    # Test valuation with registered account
    @pytest.mark.order(10)
    def test_valuation_with_registered_account(self,test_data):   
        wait = WebDriverWait(self.browser, 10)   
         # Login
        latest_valid_login = test_data['valid_logindetails'][-1]
        login_page = LoginPage(self.browser)
        login_page.login(latest_valid_login['email_address'], latest_valid_login['password'])
        
        # Ensure login was successful
        #wait.until(EC.url_contains("Estate"))
        assert login_page.retrieve_success_message(), "Login failed!"

         # go to Valuation page and open the form
        base_page=BasePage(self.browser)
        base_page.open_valuation_property_page()


        
        # assert location tab loaded
        location=Location(self.browser)
        assert location.is_loaded(), "Failed to load Location Tab!"
        location.accept_cookies() 
        location.fill_location_details(test_data['profile_details'])
        location.set_map_location('29.334485587606', '76.940034751542')

        # Navigate to Description Tab
        location.go_to_tab("description-tab")
        description = Description(self.browser)
        assert description.is_val_description_loaded(), "Failed to load Description Tab!"
        description.fill_property_valuation_description(test_data['property_details'][0])

        # Navigate to Listing Tab
        description.go_to_tab("listing-tab")
        listing = Listing(self.browser)
        #assert listing.is_val_listing_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_valuation_details()

        # Navigate to Media Tab
        listing.go_to_tab("media-tab")
        time.sleep(3)
        media = Media(self.browser)
        #assert media.is_loaded(), "Failed to load Media Tab!"
        media.Upload_media_valuation()

        # Navigate to Amenities Tab
        media.go_to_tab("amenities-tab")
        amenities = Amenities(self.browser)
        assert amenities.is_loaded(), "Failed to load Amenities Tab!"
        amenities.select_amenities()
        amenities.submit_valuation()
        amenities.assert_valuation_form()  

        

       
      

