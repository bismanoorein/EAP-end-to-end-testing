import time
import pytest
from pages.mobile.PostFreeAdMobile.amenities_tab_mob import Amenities
from pages.mobile.PostFreeAdMobile.description_tab_mob import Description
from pages.mobile.PostFreeAdMobile.listing_tab_mob import Listing
from pages.mobile.PostFreeAdMobile.location_tab_mob import Location
from pages.mobile.PostFreeAdMobile.media_tab_mob import Media
from pages.mobile.PostFreeAdMobile.valuation_page_mob import Valuation
from pages.basepage import BasePage
from utilities.driverbasetest import BaseTest
from tests.conftest import setup_and_teardown, test_data  


@pytest.mark.usefixtures("setup_and_teardown", "test_data")  
class TestValuation(BaseTest):
    
       
   # Test valuation with NON registered account
    def test_valuation_with_non_registered_account(self,test_data): 

          # go to Valuation page and open the form
        base_page=BasePage(self.browser)
        location=Location(self.browser)
        location.accept_cookies()  
        base_page.open_valuation_property_page()
       

        valuation=Valuation(self.browser)
        
        valuation.free_property_valuation()
                
        # assert location tab loaded
        
        assert location.is_loaded(), "Failed to load Location Tab!"  
        time.sleep(2)             
        location.fill_location_details(test_data['profile_details'][-1])
        location.set_map_location('29.334485587606', '76.940034751542')

        # Navigate to Description Tab
        location.go_to_tab("description-tab")
        description = Description(self.browser)
        assert description.is_val_description_loaded(), "Failed to load Description Tab!"
        description.fill_property_valuation_description(test_data['property_details'][0])

        # Navigate to Listing Tab
        #description.go_to_tab("listing-tab")
        listing = Listing(self.browser)
        #assert listing.is_val_listing_loaded(), "Failed to load Listing Tab!"
        listing.fill_listing_valuation_details()

        # Navigate to Media Tab
        listing.go_to_tab("media-tab")
        time.sleep(3)
        media = Media(self.browser)
        #assert media.is_loaded(), "Failed to load Media Tab!"
        media.Upload_media()

        # Navigate to Amenities Tab
        media.go_to_tab("amenities-tab")
        amenities = Amenities(self.browser)
        assert amenities.is_loaded(), "Failed to load Amenities Tab!"
        amenities.select_amenities()
        amenities.go_to_preview()
        amenities.submit_valuation()
        #amenities.assert_valuation_form()                
       
       