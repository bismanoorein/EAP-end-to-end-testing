import datetime
from pages.basepage import BasePage
from pages.mobile.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob


class Valuation(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators_mob = AddPropertyLocatorsMob()

    def navigate_to_valuation_form(self):
            base_url=self.browser.current_url
            valuation_page_url=base_url+ 'https://staging.estateagentpower.com/valuation-intro'
            #valuation_page_url=base_url+'valuation-intro'
            self.browser.get(valuation_page_url)

    

    def free_property_valuation(self):
            self.click(self.locators_mob.valuation_mobile)   
            self.click(self.locators_mob.name)   
            self.type(self.locators_mob.name,"Automated Valuation")
        #     time.sleep(2)  
            self.click(self.locators_mob.email)      
            self.type(self.locators_mob.email,"sellertest29+automated_valuation@gmail.com")        
        #     time.sleep(2)
            self.click(self.locators_mob.submit)
        
            
