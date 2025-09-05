import time
from pages.basepage import BasePage
from pages.mobile.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob

class Location(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators_mob = AddPropertyLocatorsMob()
        
        

    def is_loaded(self):
        """Verify Location Tab is loaded."""
        return self.wait_for_element(self.locators_mob.success_message_location)
    

        
    def save_property_type(self,property_type):
        self.prop_type(property_type)
        self.browser.execute_script("")
        self.click(self.locators_mob.next_button)            
        

    def fill_location_details(self, profile_details):
        
        """Fill location details from test data."""     
        country_name=profile_details['country_name']
        element=self.wait_for_element(self.locators_mob.state)
        self.browser.execute_script("arguments[0].scrollIntoView();", element)
        state_name=profile_details['state_name']
        time.sleep(2)
        city_name=profile_details['city_name']
        flat_num=profile_details['flat_num']
        street=profile_details['street']
        zipcode=profile_details['zipcode']
        self.set_country(country_name)
        time.sleep(2)  
        self.wait_for_element(self.locators_mob.state)
        self.set_state(state_name)
        time.sleep(2)  
        self.wait_for_element(self.locators_mob.city)
        self.set_city(city_name)
        time.sleep(2)         
        self.set_housenum(flat_num)    
        self.set_zipcode(zipcode)
        time.sleep(2)  
        self.set_street(street)      
        time.sleep(2)  

    def save_location_tab_info(self):
        save_button=self.wait_for_element(self.locators_mob.save_next_button)
        self.browser.execute_script('arguments[0].click()', save_button)


    def set_country(self,country_name):
         # Wait for country dropdown to be present and select country by visible text
         self.wait_for_elements(self.locators_mob.country)   
         self.select_from_dropdown(self.locators_mob.country,country_name)
   
    def set_state(self,state_name):       
            # Wait for state dropdown to be present and select state by visible text
         self.wait_for_elements(self.locators_mob.state) 
         
         self.select_from_dropdown(self.locators_mob.state,state_name)
           
    def set_city(self,city_name): 
            # Wait for city dropdown to be present and select city by visible text
         self.wait_for_elements(self.locators_mob.city)   
         self.select_from_dropdown(self.locators_mob.city,city_name)
                  

    
    def set_housenum(self,flat_number):         
         self.type(self.locators_mob.house_num,flat_number)       

            # Send keys to street field
    def set_street(self,street):         
         self.type(self.locators_mob.street,street)
    
    
    
    def set_zipcode(self,zip):         
         self.type(self.locators_mob.zipcode,zip)   

    def set_lat_long_mobile(self, latitude, longitude): 
         self.type(self.locators_mob.lat_mob,latitude) 
         self.type(self.locators_mob.long_mob,longitude)          
    
     
            
    def prop_type(self, property_type):
        if property_type=="Residential":
         select_prop_residential = self.wait_for_element(self.locators_mob.property_type)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)
        if property_type=="Commercial" :
         select_prop_residential = self.wait_for_element(self.locators_mob.property_type)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)
        else:
         select_prop_residential = self.wait_for_element(self.locators_mob.property_type)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)

    def accept_cookies(self):
        setcookies=self.wait_for_element(self.locators_mob.mob_cookies)
        self.browser.execute_script("arguments[0].click()",setcookies)
         
               

        
         