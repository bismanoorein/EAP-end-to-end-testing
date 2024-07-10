


import time
import pytest
from  selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.search_property_page import Search
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tests.driverbasetest import BaseTest
  
  
class TestSearch(BaseTest):
    
    def test_search_property_in_london(self):
        search_in_london=Search(self.browser)
        search_in_london.open()
        city_name="London"
        search_in_london.search_city(city_name)
            # Wait for the total homes element to be visible
        total_homes = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located((By.XPATH, "//span[@id='tatal_homes']"))
            )
            
            # Extract the text of the total homes element
        total_homes_text = total_homes.text
            
            # Print the total number of homes displayed
        print("The total number of homes displayed:", total_homes_text)
            
            # Assert that the total homes element is displayed
        assert total_homes.is_displayed()
        