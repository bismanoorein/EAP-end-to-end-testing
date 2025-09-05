import random
import time
from pages.web.PostFreeAd.locators import AddPropertyLocators
from pages.basepage import BasePage
from selenium.common.exceptions import NoSuchElementException,TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

class Description(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()
        self.wait = WebDriverWait(self.browser, 10)

    # def is_loaded(self):
    #     """Verify Description Tab is loaded."""
    #     return self.wait_for_element(self.locators.success_message_description)
    
 

    def is_val_description_loaded(self):
        """Verify Description Tab is loaded."""
        return self.wait_for_element(self.locators.success_message_valuation_description)
   
    def save_tab_details(self):
        self.click(self.locators.submit_button_tosavetab)
    
    # def fill_property_description(self, property_details):
    #     """Fill in property self details."""
    #     self.wait_for_element(self.locators.title)
    #     random_title = random.choice(property_details['titles'])
    #     self.set_property_title(random_title)
    #     self.enter_property_description(property_details['description'])
    #     self.select_property_status('New')
    #     self.select_freehold()
    #     self.enter_price_details(property_details['asking_price'])
    #     self.enter_minimum_price(property_details['minimum_price'])
    #     self.select_exclusive()
    #     self.auto_accept_offer()
    #     self.accept_less_than_min_offer()
    #     time.sleep(2)
    #     return random_title
    
    def fill_basic_details(self,property_details):
        self.select_property_status('New')
        self.select_freehold()
        self.enter_price_details(property_details['asking_price'])
        self.enter_minimum_price(property_details['minimum_price'])
        self.select_exclusive()
        self.auto_accept_offer()
        self.accept_less_than_min_offer()
        time.sleep(2)
    
    def fill_property_valuation_description(self, property_details):
        """Fill in property self details."""       
        self.enter_property_description(property_details['description'])
        self.select_property_status('New')
        self.select_freehold()
        time.sleep(3)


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
        # Wait for the self field to be visible
        try:            
           self.type(self.locators.description,property_description)
        except TimeoutException:
           self.type(self.locators.description_val,property_description)
            
    def select_property_status(self,select_status):    
        self.select_from_dropdown(self.locators.prop_status,select_status)
      
    def select_freehold(self):   
        self.browser.execute_script('$("#free_hold").trigger("click")')
        self.browser.execute_script('$("#no_shared").trigger("click")')

    def enter_price_details(self,asking_price):   # Wait for asking price element to be present and send keys
        self.type(self.locators.asking_price,asking_price)

    def enter_minimum_price(self,min_price):  # Wait for asking price element to be present and send keys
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

    def accept_i_am_agent(self) :
        try:
              agent_chk_box=self.wait_for_element(self.locators.agent)
              self.browser.execute_script('arguments[0].click()', agent_chk_box)  
        except TimeoutError:
              print("User is not an agent")      
