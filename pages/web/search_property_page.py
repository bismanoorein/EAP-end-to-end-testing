from selenium.webdriver.common.by import By

from pages.basepage import BasePage
from pages.general_locators import General_Locators
from selenium.webdriver.support.ui import WebDriverWait

class Search(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators=General_Locators()
        self.wait=WebDriverWait(self.browser, 10)     
        
    def search_city(self, city):
        #self.driver.find_element(*self.search_box).send_keys(search_box)
        self.type(self.locators.search_box,city)
        self.click(self.locators.search_icon)

    def select_residential(self):
        self.select_from_dropdown(self.locators.property_type,"Commercial")
        
        
    def retrieve_no_property_message(self):
        return self.retrieve_element_text()

