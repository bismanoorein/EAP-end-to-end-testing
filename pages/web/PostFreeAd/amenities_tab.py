import datetime
import random
import time
from pages.basepage import BasePage
from pages.web.PostFreeAd.locators import AddPropertyLocators
from utilities.util import availability_date
from selenium.webdriver.support.ui import WebDriverWait

class Amenities(BasePage):
     def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()
        self.wait=WebDriverWait(self.browser, 10)

     def is_loaded(self):
         """Verify Description Tab is loaded."""
         return self.wait_for_element(self.locators.success_message_amenities)
         


     def select_amenities(self): 
         # Add WebDriverWait with expected conditions
        checkboxes =self.wait_for_elements(self.locators.amenities_list)   
        time.sleep(3)     
        random_checkbox = random.choice(checkboxes)
        self.browser.execute_script("arguments[0].checked = true;", random_checkbox)
     
     def go_to_preview(self):
         save_button=self.wait_for_element(self.locators.save_amenities)   
         self.browser.execute_script("arguments[0].click();", save_button)
      
        
     def submit_valuation(self):
        submit=self.wait_for_element(self.locators.submit_button)
        self.browser.execute_script('arguments[0].click()', submit)        
        time.sleep(2)

     def assert_valuation_form(self):        
        swal=self.wait_for_element(self.locators.swal_msg)
        assert swal.is_displayed
        print(swal.text)  
        button_ok=self.wait_for_element(self.locators.okay)
        button_ok.click()
        time.sleep(2)   