import os
from pages.basepage import BasePage
import time
from pages.web.PostFreeAd.locators import AddPropertyLocators
from selenium.webdriver.support.ui import WebDriverWait


class PreviewPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()
    def is_loaded(self,title):
          """Verify preview page  is loaded."""
          return self.wait_for_element(self.locators.success_message_preview)

    def requires_profile_completion(self):
        success_message=self.wait_for_element(self.locators.success_message_preview)
        if success_message.text.__contains__('complete profile') !=-1:
           return bool
        


    def open_sign_agreement(self):
        accept_terms=self.wait_for_element(self.locators.terms_condn)
        self.browser.execute_script('arguments[0].click()',accept_terms)
        time.sleep(1)
        sign_agrmnt_btn=self.wait_for_element_to_be_clickable(self.locators.sign_agrmnt)
        self.browser.execute_script('arguments[0].click()',sign_agrmnt_btn)
        time.sleep(3)
        self.browser.switch_to.window
        # Get the handles of both tabs
        tabs = self.browser.window_handles

        # Switch to the second tab
        self.browser.switch_to.window(tabs[1])

        # Perform actions in the second tab
        print("Switched to second tab:", self.browser.title)
   
    def submit_property(self):
         accept_terms=self.wait_for_element_to_be_clickable(self.locators.terms_condn)
         self.browser.execute_script('arguments[0].click()', accept_terms) 
         submit_button=self.wait_for_element_to_be_clickable(self.locators.submit_button)
         self.browser.execute_script('arguments[0].click()', submit_button)
         time.sleep(2)
         
   
         
    def assert_submit_successfully(self):
        alert=self.wait_for_element(self.locators.submit_popup)
        assert alert.is_displayed()
    
    def go_to_profile(self):
        """Navigate to the 'Profile Basic details' page."""
        base_url = self.browser.current_url
        profile = base_url + 'profile'
        self.browser.get(profile)
