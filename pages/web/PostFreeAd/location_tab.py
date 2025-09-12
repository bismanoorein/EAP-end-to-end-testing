import time
from pages.basepage import BasePage
from pages.web.PostFreeAd.locators import AddPropertyLocators
from selenium.common.exceptions import TimeoutException
from pages.address_api import AddressAPI  # Make sure this import path is correct

class Location(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators = AddPropertyLocators()
        
        

    def is_loaded(self):
        """Verify Location Tab is loaded."""
        return self.wait_for_element(self.locators.success_message_location)
    
    def select_property_type(self):
        self.wait_for_element(self.locators.property_type)
        self.click(self.locators.property_type)  # select proeprty type residential
        
    def save_property_type(self):
        self.click(self.locators.next_button)            
        

    def fill_location_details(self, profile_details):
        
        """Fill location details from test data."""  
           
        country_name=profile_details['country_name']
        state_name=profile_details['state_name']
        city_name=profile_details['city_name']
        flat_num=profile_details['flat_num']
        street=profile_details['street']
        zipcode=profile_details['zipcode']
        self.set_country(country_name)
        time.sleep(2)  
        self.wait_for_element(self.locators.state)
        self.set_state(state_name)
        time.sleep(3)  
        self.wait_for_element(self.locators.city)
        time.sleep(2)
        self.set_city(city_name)
        time.sleep(2)     
        self.set_flatnum(flat_num)  
        time.sleep(2)  
        self.set_pincode(zipcode)
        time.sleep(2)  
        self.set_street(street)      
        time.sleep(2)  

    def fill_valuation_location_details(self, profile_details):
        
        """Fill location details from test data."""     
        country_name=profile_details['country_name']
        state_name=profile_details['state_name']
        city_name=profile_details['city_name']
        flat_num=profile_details['flat_num']
        street=profile_details['street']
        zipcode=profile_details['zipcode']
        self.set_country(country_name)
        time.sleep(2)  
         
        self.wait_for_element(self.locators.state_loc)
        self.set_state(state_name)
        time.sleep(3)  
        self.wait_for_element(self.locators.city)
        # time.sleep(2)
        self.set_city(city_name)
        # time.sleep(2)     
        self.set_valuation_flatnum(flat_num)  
        # time.sleep(2)  
        self.set_val_pincode(zipcode)
        # time.sleep(2)  
        self.set_street(street)      
        time.sleep(2)  

    def set_country(self,country_name):
         # Wait for country dropdown to be present and select country by visible text
         self.wait_for_elements(self.locators.country)   
         self.select_from_dropdown(self.locators.country,country_name)
   
    def set_state(self,state_name):       
            # Wait for state dropdown to be present and select state by visible text
         self.wait_for_elements(self.locators.state) 
         
         self.select_from_dropdown(self.locators.state,state_name)
           
    def set_city(self,city_name): 
            # Wait for city dropdown to be present and select city by visible text
         self.wait_for_elements(self.locators.city)   
         self.select_from_dropdown(self.locators.city,city_name)
                  

            # Send keys to flat number field
    def set_flatnum(self,flat_number):       
        try:                        
            self.type(self.locators.flat_number,flat_number)            
                    
        except TimeoutException as e:
            print(e)
            self.type(self.locators.flat_number_val,flat_number)
                    
             # Send keys to flat number field
    def set_valuation_flatnum(self,flat_number):       
        self.type(self.locators.flat_number_val,flat_number)                
      
    
            # Send keys to street field
    def set_street(self,street):         
         self.type(self.locators.street,street)
    
    def set_pincode(self,zip):  
        self.type(self.locators.pincode,zip)
           

    def set_val_pincode(self,zip):  
        self.type(self.locators.zipcode,zip)    

    def set_time_zone(self, time_zone): 
        self.type(self.locators.time_zone, time_zone)

    def set_lat_long_mobile(self, latitude, longitude): 
        self.type(self.locators.lat_mob,latitude) 
        self.type(self.locators.long_mob,longitude)     
         
    


    def set_map_location(self, latitude, longitude):                 
              # Wait for latitude elements
        lat_elements = self.wait_for_elements(self.locators.latitude)        

        # Use the first element if available
        self.hidden_lat = lat_elements[0] if lat_elements else None

        # Wait for longitude elements
        
        long_elements =self.wait_for_elements(self.locators.longitude)        

        # Use the first element if available
        self.hidden_long = long_elements[0] if long_elements else None
 
        # Set values if elements are found
        if self.hidden_lat is not None and self.hidden_long is not None:
            self.browser.execute_script("arguments[0].value = arguments[1];", self.hidden_lat, latitude)
            self.browser.execute_script("arguments[0].value = arguments[1];", self.hidden_long, longitude)    

    def set_val_map_location(self, latitude, longitude): 
        # latitude, longitude = AddressAPI.get_address_api(latitude, longitude)            
              # Wait for latitude elements
        lat_elements = self.wait_for_elements(self.locators.latitude_val) 

        # Use the first element if available
        self.hidden_lat = lat_elements[0] if lat_elements else None

        long_elements =self.wait_for_elements(self.locators.longitude_val)  

        # Use the first element if available
        self.hidden_long = long_elements[0] if long_elements else None
 
        # Set values if elements are found
        if self.hidden_lat is not None and self.hidden_long is not None:
            self.browser.execute_script("arguments[0].value = arguments[1];", self.hidden_lat, latitude)
            self.browser.execute_script("arguments[0].value = arguments[1];", self.hidden_long, longitude)        
            
    def prop_type(self, property_type):
        if property_type=="Residential":
         select_prop_residential = self.wait_for_element(self.locators.prop_residential)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)
        if property_type=="Commercial" :
         select_prop_residential = self.wait_for_element(self.locators.prop_commercial)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)
        else:
         select_prop_residential = self.wait_for_element(self.locators.prop_land)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)

    def accept_cookies(self):
         self.click(self.locators.cookies)
               
    # def select_property_type(self,property_type):
    #         if property_type=="Residential":
    #            self.wait_for_element(self.locators.property_type_residential)
    #            self.click(self.locators.property_type_residential)  # select property type residential
    #         elif property_type=="Commercial":
    #             self.click(self.locators.property_type_commercial)
    #         elif property_type=="Land":
    #             self.click(self.locators.property_type_land)
