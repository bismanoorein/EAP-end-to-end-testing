from pages.web.PostFreeAd.locators import AddPropertyLocators
from pages.basepage import BasePage
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait

class Yield(BasePage):
    
    def __init__(self, browser):
        super().__init__(browser)
        self.locators = AddPropertyLocators()
        self.wait=WebDriverWait(self.browser, 10)

    def is_loaded(self):
         """Verify Description Tab is loaded."""
         return self.wait_for_element(self.locators.success_message_yield)

    def yield_calculate(self):
        self.type(self.locators.yield_value_field,189658200)
        self.type(self.locators.monthly_rent_field,15600)
        self.click(self.locators.button_calculate)
        yield_value=self.get_text(self.locators.gross_yield_display)
        return yield_value


    def set_yield_value(self):   
        # self.click(self.locators.yield_box) 
        # self.type(self.locators.yield_box,5)    
        self.click(self.locators.yield_yes)             
        self.type(self.locators.yield_box,2.5)
       
        
        

