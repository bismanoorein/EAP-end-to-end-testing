import datetime
from pages.basepage import BasePage
from pages.PostFreeAd.locators import AddPropertyLocators
from utilities.util import availability_date

class Listing(BasePage):
     def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()

     def select_structure(self, value_type): 
         # Add WebDriverWait with expected conditions
        self.select_from_dropdown(self.locators.structure_type,value_type)
        
     def enter_carpet_area(self)  :
        self.type(self.locators.carpet_area,1000)

     def select_construction_year(self)  :
        self.select_from_dropdown(self.locators.completed_yr,'2020')   
        
     def select_bedroom(self)  :
        self.select_from_dropdown(self.locators.bedroom,'5')   
     
     def select_bathroom(self)  :
        self.select_from_dropdown(self.locators.bathroom,'5')     

       
       # Select Availability handover date
     def enter_availability_date(self):
        date = availability_date()
        format_date= datetime.date.strftime(date,"%d-%m-%Y") 
        input_date=self.try_action(self.wait_for_element(self.locators.availability1))
        print(input_date)            
        if input_date:                              
          self.browser.execute_script("$('.date-input').val(arguments[0]);",format_date)
         
     def add_external_info(self):          
         self.type(self.locators.external_info,"Extra information")

     def set_visit_property_slot(self):                   
           # Wait for property visit modal button to be clickable and trigger click event
         visit_modal_button = self.wait_for_element_to_be_clickable(self.locators.visit_modal)
         self.browser.execute_script('arguments[0].click()', visit_modal_button)

         # Wait for input fields for start time and end time to be present and set values
         start_time_input = self.wait_for_element(self.locators.start_time)
         self.browser.execute_script('arguments[0].value = "11:00"', start_time_input)

         end_time_input = self.wait_for_element(self.locators.end_time)
         self.browser.execute_script('arguments[0].value = "15:00"', end_time_input)     
                
         #self.browser.find_element(By.XPATH,"//div[@class='copy-days']//input[@value='SUNDAY']").click()    # mark checkbox sunday for same slot availablity
         self.browser.execute_script('$("#btn-save-slots").trigger("click")')  # save slots
            
         self.browser.execute_script('$(".swal-button--confirm").trigger("click")') # Click ok on popup
         self.wait_for_jquery_to_complete()
         self.browser.execute_script('$(".swal-button--confirm").trigger("click")')
         #self.browser.find_element(self.close_slot).click()  # close property visit model       
         