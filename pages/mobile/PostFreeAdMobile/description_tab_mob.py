import random
import time
from pages.mobile.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
from pages.basepage import BasePage
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait

class Description(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators_mob = AddPropertyLocatorsMob()
        self.wait = WebDriverWait(self.browser, 10)

    def is_loaded(self):
        """Verify Description Tab is loaded."""
        return self.wait_for_element(self.locators_mob.success_message_description)
    
       
    def save_tab_details(self):  
        save_details=self.wait_for_element(self.locators_mob.savenext_button)      
        self.browser.execute_script('arguments[0].click()',save_details)
        time.sleep(2)

    def save_price(self):
        save_price=self.wait_for_element(self.locators_mob.save_price)  
        self.browser.execute_script('arguments[0].click()',save_price) 
    
    def fill_property_description(self, property_details):
        """Fill in property self details."""
        random_title = random.choice(property_details['titles'])
        self.set_property_title(random_title)
        self.enter_property_description(property_details['description'])
        return random_title

    def fill_price(self, property_details):    
        self.enter_price_details(property_details['asking_price'])
        self.enter_minimum_price(property_details['minimum_price'])
        self.select_exclusive()
        self.auto_accept_offer()
        self.accept_less_than_min_offer()
        self.auto_accept_offer()
        time.sleep(2)
        
    def scroll_to_save_button(self):
        save_button=self.wait_for_element(self.locators_mob.savenext_button)
        self.browser.execute_script("arguments[0].scrollIntoView();",save_button)
    
    
    
    def check_agency_box(self):
        try:
            agent_box=self.wait_for_element(self.locators_mob.agent)
            if agent_box:
              self.browser.execute_script('arguments[0].click()', agent_box)
        except NoSuchElementException:
            print("This user is not an agent")     

    def set_property_title(self, property_title):
        # Wait for the title field to be visible
        title_field = self.wait_for_element(self.locators_mob.title)
        
        # Click the field (if necessary, based on the UI)
        title_field.click()
        
        # Enter the property title
        title_field.send_keys(property_title)

    def enter_property_description(self, property_description):
        # Wait for the self field to be visible
        self.type(self.locators_mob.description,property_description)
        
            
    def select_property_category(self):    
        self.click(self.locators_mob.prop_category)
      
    def select_freehold(self):   
        self.browser.execute_script('$("#propertyTypeFreehold").trigger("click")')
        
    def enter_price_details(self,asking_price):   # Wait for asking price element to be present and send keys
        self.type(self.locators_mob.property_price,asking_price)

    def enter_minimum_price(self,min_price):  # Wait for asking price element to be present and send keys
        self.type(self.locators_mob.minimum_offer_price,min_price)    

    def select_exclusive(self):
        select_exclusive=self.wait_for_element(self.locators_mob.exclusive_prop)
        self.browser.execute_script('arguments[0].click()', select_exclusive)

    def auto_accept_offer(self):
        auto_accept_offer_button=self.wait_for_element_to_be_clickable(self.locators_mob.accpet_offer_greaterthan_minimum_price)
        self.browser.execute_script('arguments[0].click()', auto_accept_offer_button)


    def accept_less_than_min_offer(self):
        yes_min_offer_button=self.wait_for_element_to_be_clickable(self.locators_mob.accept_offer_less_than_min_price)
        self.browser.execute_script('arguments[0].click()', yes_min_offer_button)

    def accept_i_am_agent(self) :
        try:
              agent_chk_box=self.wait_for_element(self.locators_mob.agent)
              self.browser.execute_script('arguments[0].click()', agent_chk_box)  
        except TimeoutError:
              print("User is not an agent")      
