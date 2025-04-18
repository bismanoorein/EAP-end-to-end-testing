import datetime
from pages.basepage import BasePage
from pages.web.PostFreeAd.locators import AddPropertyLocators
from selenium.webdriver.support.ui import WebDriverWait


class Valuation(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()

    def navigate_to_valuation_form(self):
            base_url=self.browser.current_url
            valuation_page_url=base_url+ 'property-add/valuation/bG9jYXRpb24tdGFi'
            #valuation_page_url=base_url+'valuation-intro'
            self.browser.get(valuation_page_url)

    

    def free_property_valuation(self):
            self.click(self.locators.valuation)   
            self.click(self.locators.name)   
            self.type(self.locators.name,"Automated Valuation")
        #     time.sleep(2)  
            self.click(self.locators.email)      
            self.type(self.locators.email,"sellertest29+automated_valuation@gmail.com")        
        #     time.sleep(2)
            self.click(self.locators.submit)
        
            
