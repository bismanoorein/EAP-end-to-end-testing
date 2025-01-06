from pages.basepage import BasePage
from pages.PostFreeAd.locators import AddPropertyLocators

class EapPackage(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators = AddPropertyLocators()


    def package_tab(self): 
        self.click(self.locators.consent_checkbox)
        
        
    def navigate_to_preview(self):
        self.browser.execute_script("getDynamicSection('preview-tab','')")