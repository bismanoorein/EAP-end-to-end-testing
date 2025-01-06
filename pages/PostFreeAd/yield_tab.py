from pages.PostFreeAd.locators import AddPropertyLocators
from pages.basepage import BasePage
from selenium.common.exceptions import NoSuchElementException

class Yield(BasePage):
    
    def __init__(self, browser):
        super().__init__(browser)
        self.locators = AddPropertyLocators()

    def yield_calculate(self):
        self.type(self.locators.yield_value_field,189658200)
        self.type(self.locators.monthly_rent_field,15600)
        self.click(self.locators.button_calculate)
        yield_value=self.get_text(self.locators.gross_yield_display)
        return yield_value


    def yield_tab(self):   
        self.click(self.locators.yield_box) 
        self.type(self.locators.yield_value_field,5)       
        