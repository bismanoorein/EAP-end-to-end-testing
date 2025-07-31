from pages.address_api import AddressAPI
import pytest
from tests.conftest import setup_and_teardown, test_data
from utilities.driverbasetest import BaseTest    
 

class TestAddressAPI(BaseTest):
    @pytest.mark.SmokeTest
    def test_get_address_api(self):
        address_api = AddressAPI(self.browser)
        postcode = "ID1 1QD"  # Example postcode
        result = address_api.get_address_api(postcode)
        
        assert result is not None, "Address API returned no result"
        assert 'latitude' in result, "Latitude not found in API response"
        assert 'longitude' in result, "Longitude not found in API response"
        assert 'street' in result, "Street not found in API response"
        assert 'flat' in result, "Flat not found in API response"

        address=AddressAPI(self.browser)
        lat, long=address.get_address_api("IDq IDD")
        assert lat is not None, "Latitude should not be None"
        assert long is not None, "Longitude should not be None"