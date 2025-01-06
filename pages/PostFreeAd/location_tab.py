from pages.basepage import BasePage
from pages.PostFreeAd.locators import AddPropertyLocators

class Location(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators = AddPropertyLocators()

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
         self.type(self.locators.flat_number,flat_number)
           

            # Send keys to street field
    def set_street(self,street):         
         self.type(self.locators.street,street)
    
    def set_zipcode(self,zip):  
         self.type(self.locators.pincode,zip)
    
    def setlocation(self, latitude, longitude):                 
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
            
    def prop_type(self, property_type):
        if property_type=="Residential":
         select_prop_residential = self.wait_for_element(self.locators.property_type)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)
        if property_type=="Commercial" :
         select_prop_residential = self.wait_for_element(self.locators.property_type)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)
        else:
         select_prop_residential = self.wait_for_element(self.locators.property_type)
         self.browser.execute_script('arguments[0].click()', select_prop_residential)

    def accept_cookies(self):
         self.click(self.locators.cookies)
         