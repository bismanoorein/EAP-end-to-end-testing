from pages.basepage import BasePage
from pages.web.PostFreeAd.locators import AddPropertyLocators
from selenium.webdriver.support.ui import WebDriverWait

class EapPackage(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators = AddPropertyLocators()
        self.wait=WebDriverWait(self.browser, 10)

    def is_loaded(self):
         """Verify EAP Package Tab is loaded."""
         return self.wait_for_element(self.locators.success_message_eap_package)
   
    def accept_terms_and_continue(self):
        self.accept_terms()
        self.navigate_to_preview()




    def accept_terms(self): 
        self.click(self.locators.consent_checkbox)
        
        
    def navigate_to_preview(self):
        self.browser.execute_script("getDynamicSection('preview-tab','')")