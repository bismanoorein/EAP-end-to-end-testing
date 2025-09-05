import datetime
import time
from pages.basepage import BasePage
from pages.web.PostFreeAd.locators import AddPropertyLocators
from selenium.webdriver.support.ui import WebDriverWait


class Listing(BasePage):
     def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()
        self.wait = WebDriverWait(self.browser, 10)

     def is_loaded(self):
        """Verify listing Tab is loaded."""
        return self.wait_for_element(self.locators.success_message_listing)
     
     def is_val_listing_loaded(self):
        """Verify Listing Tab is loaded."""
        return self.wait_for_element(self.locators.success_message_valuation_listing)

     def fill_listing_details(self):
        """Fill in the self details."""
        self.wait_for_element(self.locators.structure_type)  # Ensure structure type is loaded
        self.select_structure("House")   # structure type is House
        self.enter_carpet_area()
        self.select_construction_year()
        self.select_bedroom()
        self.select_bathroom()
        self.enter_availability_date()
        self.add_external_info() 
        
        #self.rental_info()       
        

     def fill_listing_valuation_details(self):
        """Fill in the self details."""
        self.select_structure("House")   # structure type is House
        self.enter_carpet_area()
        self.select_construction_year()
        self.select_bathroom()
        self.select_bedroom()
       
        
        
        

     def select_structure(self, value_type): 
         # Add WebDriverWait with expected conditions
        try:
           self.select_from_dropdown(self.locators.structure_type,value_type)
        except:
           self.select_from_dropdown(self.locators.structure_type_val,value_type)   
        
     def enter_carpet_area(self):
        try:
          self.type(self.locators.carpet_area,1000)
        except:
          self.type(self.locators.carpet_area_val,1000)   
       

     def select_construction_year(self):
        try:
         self.select_from_dropdown(self.locators.completed_yr,'2020')  
        except:
         self.select_from_dropdown(self.locators.completed_yr_val,'2020')    
        
     def select_bedroom(self)  :
        try:
          self.select_from_dropdown(self.locators.bedroom,'5')   
        except:
          self.select_from_dropdown(self.locators.bedrooms_val,'5')  
           
     def select_bathroom(self)  :
        try:
           self.select_from_dropdown(self.locators.bathroom,'5')    
        except:
           self.select_from_dropdown(self.locators.bathroom_val,'5')     

       
       # Select Availability handover date
     def enter_availability_date(self):   
         date=datetime.datetime.now()      
         format_date = datetime.date.strftime(date,"%Y-%m-%d")
         input_date=self.wait_for_element(self.locators.availability1)
         print(input_date)            
         if input_date:                              
           self.browser.execute_script("$('.date-input').val(arguments[0]);",format_date)
         
     def add_external_info(self):          
         self.type(self.locators.external_info,"Extra information")

     def rental_info(self):
         ongoing_rental_chkbox=self.wait_for_element_to_be_clickable(self.locators.ongoing_rental_yes)
         self.browser.execute_script('arguments[0].click()', ongoing_rental_chkbox)
         continue_yes=self.wait_for_element_to_be_clickable(self.locators.continue_rental)
         self.browser.execute_script('arguments[0].click()',continue_yes )
         self.wait_for_element(self.locators.monthly_rent)
         self.type(self.locators.monthly_rent,1500)
         self.wait_for_element(self.locators.annual_rent_increment)       
         self.type(self.locators.annual_rent_increment,8)
        

     def set_visit_property_slot(self):                   
         # Wait for property visit modal button to be clickable and trigger click event
         self.wait_for_element(self.locators.visit_modal)
         visit_modal_button = self.wait_for_element_to_be_clickable(self.locators.visit_modal)
         self.browser.execute_script('arguments[0].click()', visit_modal_button)
         time.sleep(2)

         # Wait for input fields for start time and end time to be present and set values
         select_day= self.wait_for_element(self.locators.select_monday)
         self.browser.execute_script('arguments[0].click()', select_day)

         select_time = self.wait_for_element(self.locators.select_time)
         self.browser.execute_script('arguments[0].click()', select_time)

         # start_time_input = self.wait_for_element(self.locators.start_time)
         # self.browser.execute_script('arguments[0].value = "11:00"', start_time_input)

         # end_time_input = self.wait_for_element(self.locators.end_time)
         # self.browser.execute_script('arguments[0].value = "15:00"', end_time_input)     
                
         #self.browser.find_element(By.XPATH,"//div[@class='copy-days']//input[@value='SUNDAY']").click()    # mark checkbox sunday for same slot availablity
         self.browser.execute_script('$("#btn-save-slots").trigger("click")')  # save slots
            
         #self.browser.execute_script('$(".swal-button--confirm").trigger("click")') # Click ok on popup
         self.wait_for_jquery_to_complete()
         self.browser.execute_script('$(".swal-button--confirm").trigger("click")')
         self.wait_for_jquery_to_complete()
         time.sleep(2)  # Wait for the modal to close
         #self.browser.find_element(self.close_slot).click()  # close property visit model       
      
      
           