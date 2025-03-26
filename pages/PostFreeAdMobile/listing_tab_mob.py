import datetime
import time
from pages.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
from pages.basepage import BasePage
from selenium.webdriver.support.ui import WebDriverWait


class Listing(BasePage):
     def __init__(self, driver):
        super().__init__(driver)
        self.locators_mob = AddPropertyLocatorsMob()
        self.wait = WebDriverWait(self.browser, 10)

     def is_loaded(self):
        """Verify listing Tab is loaded."""
        return self.wait_for_element(self.locators_mob.success_message_listing)
     
   #   def is_val_listing_loaded(self):
   #      """Verify Listing Tab is loaded."""
   #      return self.wait_for_element(self.locators_mob.success_message_valuation_listing)

     def fill_listing_details(self):
        """Fill in the self details."""
        self.enter_plot_area()
        self.enter_carpet_area()
        self.select_construction_year()
        self.select_bedroom()
        self.select_bathroom()
        self.enter_availability_date()      
        self.select_structure("House")
        time.sleep(2)
        self.rental_info()       
        

     def fill_listing_valuation_details(self):
        """Fill in the self details."""
        self.select_structure("House")   # structure type is House
        self.enter_carpet_area()
        self.select_construction_year()
        self.select_bedroom()
        self.select_bathroom()
        
        
        

     def select_structure(self, value_type): 
         # Add WebDriverWait with expected conditions
        self.select_from_dropdown(self.locators_mob.structure_type,value_type)
        
     def enter_carpet_area(self)  :
        self.type(self.locators_mob.carpet_area,1000)

     def enter_plot_area(self)  :
        self.type(self.locators_mob.plot_size,1223)   
       

     def select_construction_year(self)  :
        self.select_from_dropdown(self.locators_mob.built_year,'2020')   
        
     def select_bedroom(self)  :
        self.select_from_dropdown(self.locators_mob.bedroom,'5')   
     
     def select_bathroom(self)  :
        self.select_from_dropdown(self.locators_mob.bathroom,'5')     

       
       # Select Availability handover date
     def enter_availability_date(self):   
         date=datetime.datetime.now()      
         format_date = datetime.date.strftime(date,"%d-%m-%Y")
         input_date=self.wait_for_element(self.locators_mob.availability_date)
         self.type(self.locators_mob.availability_date,format_date)
         print(input_date)        
         # self.browser.execute_script("$('.form-control form-control-lg').val(arguments[0]);",format_date)
   

     def rental_info(self):
         ongoing_rental_chkbox=self.wait_for_element_to_be_clickable(self.locators_mob.ongoing_rental_yes)
         self.browser.execute_script('arguments[0].click()', ongoing_rental_chkbox)
         continue_yes=self.wait_for_element_to_be_clickable(self.locators_mob.continue_rental)
         self.browser.execute_script('arguments[0].click()',continue_yes )
         
         self.type(self.locators_mob.monthly_rent,15699)
         self.type(self.locators_mob.maintenance_fee,12360)
         self.type(self.locators_mob.annual_fee, 100999)
         self.wait_for_element(self.locators_mob.annual_rent_increment)       
         self.type(self.locators_mob.annual_rent_increment,8)
        

     def set_visit_property_slot(self):     
        self.select_from_dropdown(self.locators_mob.select_day,'Monday')              
         #   # Wait for property visit modal button to be clickable and trigger click event
         # visit_day = self.wait_for_element_to_be_clickable(self.locators_mob.select_day)
         # self.select_from_dropdown(self.locators_mob.select_day,'Monday')

         # # Wait for input fields for start time and end time to be present and set values
         # start_time_input = self.wait_for_element(self.start_time)
         # self.browser.execute_script('arguments[0].value = "11:00"', start_time_input)

         # end_time_input = self.wait_for_element(self.end_time)
         # self.browser.execute_script('arguments[0].value = "15:00"', end_time_input)     
                
         # #self.browser.find_element(By.XPATH,"//div[@class='copy-days']//input[@value='SUNDAY']").click()    # mark checkbox sunday for same slot availablity
         # self.browser.execute_script('$("#btn-save-slots").trigger("click")')  # save slots
            
         # self.browser.execute_script('$(".swal-button--confirm").trigger("click")') # Click ok on popup
         # self.wait_for_jquery_to_complete()
         # self.browser.execute_script('$(".swal-button--confirm").trigger("click")')
         # #self.browser.find_element(self.close_slot).click()  # close property visit model       
      
      
           