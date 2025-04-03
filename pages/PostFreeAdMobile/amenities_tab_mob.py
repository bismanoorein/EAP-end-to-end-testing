import datetime
import random
import time
from pages.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
from pages.basepage import BasePage
from pages.PostFreeAd.locators import AddPropertyLocators
from utilities.util import availability_date
from selenium.webdriver.support.ui import WebDriverWait

class Amenities(BasePage):
     def __init__(self, driver):
        super().__init__(driver)
        self.locators_mob = AddPropertyLocatorsMob()
        self.wait=WebDriverWait(self.browser, 10)

     def is_loaded(self):
         """Verify amenities Tab is loaded."""
         return self.wait_for_element(self.locators_mob.success_message_amenities)
         


     def select_amenities(self): 
         # Add WebDriverWait with expected conditions   
        amenity=self.wait_for_element(self.locators_mob.amenity)
        self.browser.execute_script('arguments[0].click()', amenity)  
 
      
        
     def submit_valuation(self):
        submit=self.wait_for_element(self.locators.submit_button_valuation)
        self.browser.execute_script('arguments[0].click()', submit)        
        time.sleep(2)

     def assert_valuation_form(self):        
        swal=self.wait_for_element(self.locators.swal_msg)
        assert swal.is_displayed
        print(swal.text)  
        button_ok=self.wait_for_element(self.locators.okay)
        button_ok.click()
        time.sleep(2)   