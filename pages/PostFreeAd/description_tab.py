from pages.PostFreeAd.locators import AddPropertyLocators
from pages.basepage import BasePage
from selenium.common.exceptions import NoSuchElementException

class Description(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()



    def check_agency_box(self):
        try:
            agent_box=self.wait_for_element(self.locators.agent)
            if agent_box:
              self.browser.execute_script('arguments[0].click()', agent_box)
        except NoSuchElementException:
            print("This user is not an agent")     

    def set_property_title(self, property_title):
        # Wait for the title field to be visible
        title_field = self.wait_for_element(self.locators.title)
        
        # Click the field (if necessary, based on the UI)
        title_field.click()
        
        # Enter the property title
        title_field.send_keys(property_title)

    def enter_property_description(self, property_description):
        # Wait for the description field to be visible
        self.type(self.locators.description,property_description)
        
            
    def select_propery_status(self,select_status):    
        self.select_from_dropdown(self.locators.prop_status,select_status)
      
    def select_freehold(self):   
        self.browser.execute_script('$("#free_hold").trigger("click")')
        self.browser.execute_script('$("#no_shared").trigger("click")')

    def enter_price_details(self,asking_price):   # Wait for asking price element to be present and send keys
        self.type(self.locators.asking_price,asking_price)

    def enter_minimu_price(self,min_price):  # Wait for asking price element to be present and send keys
        self.type(self.locators.minimum_price,min_price)    

    def select_exclusive(self):
        select_exclusive=self.wait_for_element(self.locators.exclusive_prop)
        self.browser.execute_script('arguments[0].click()', select_exclusive)

    def auto_accept_offer(self):
        auto_accept_offer_button=self.wait_for_element_to_be_clickable(self.locators.accpet_offer_greaterthan_minimum_price)
        self.browser.execute_script('arguments[0].click()', auto_accept_offer_button)


    def accept_less_than_min_offer(self):
        yes_min_offer_button=self.wait_for_element_to_be_clickable(self.locators.accept_offer_less_than_min_price)
        self.browser.execute_script('arguments[0].click()', yes_min_offer_button)
         