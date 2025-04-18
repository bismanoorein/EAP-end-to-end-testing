import datetime
import time
from pages.mobile.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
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
     
     def save_listing(self):
        save_listing=self.wait_for_element(self.locators_mob.save_listing)
        self.browser.execute_script('arguments[0].click()', save_listing)


     def save_visit_slot(self):
        self.click(self.locators_mob.save_visit_slot)
        time.sleep(2)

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
        time.sleep(3)     
        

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
         date=datetime.datetime.now()+ datetime.timedelta(days=1)      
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
        