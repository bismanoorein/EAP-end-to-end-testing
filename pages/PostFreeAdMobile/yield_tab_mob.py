from pages.PostFreeAd.locators import AddPropertyLocators
from pages.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
from pages.basepage import BasePage
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait

class Yield(BasePage):
    
    def __init__(self, browser):
        super().__init__(browser)
        self.locators_mob= AddPropertyLocatorsMob()
        self.wait=WebDriverWait(self.browser, 10)

    def is_loaded(self):
         """Verify yield Tab is loaded."""
         return self.wait_for_element(self.locators_mob.success_message_yield)

    def yield_calculate(self):
        self.type(self.locators.yield_value_field,189658200)
        self.type(self.locators.monthly_rent_field,15600)
        self.click(self.locators.button_calculate)
        yield_value=self.get_text(self.locators.gross_yield_display)
        return yield_value


    def set_yield_value(self):
        yield_yes=self.wait_for_element(self.locators_mob.yield_yes)            
        self.browser.execute_script('arguments[0].click()',yield_yes)             
        self.type(self.locators_mob.yield_box,2.5)
        
        

