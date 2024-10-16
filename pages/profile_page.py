
import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.common.exceptions import NoSuchElementException
from utilities.util import create_dob,generate_random_phone_number
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class ProfilePage:
    def __init__(self, driver):
        self.browser = driver
       
        
    

        # Locators
        self.fname = (By.ID, "first_name")
        self.lname = (By.ID, "last_name")
        self.phone_number = (By.ID, "phone_number")
        self.verify_phone_button=(By.ID, "verify_button")
        self.otp_field=(By.ID, "otp")
        self.submit_otp=(By.ID, "submit_otp_button")
        self.otp_success_confirm=(By.XPATH,"//div[@class='swal-modal']//button[@class='swal-button swal-button--confirm' ]")
        self.dob=(By.ID,"date_of_birth")
        self.birth_place=(By.ID,"place_of_birth")
        self.id_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='identity_proof']")
        self.address_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='address_proof']")
        self.country=(By.ID,"country")
        self.state=(By.ID,"state")
        self.city=(By.XPATH,"//select[ @id='city']")
        #self.flat_number=(By.NAME,"flat_no")
        self.flat_number=(By.XPATH,"//input[@id='plotNo']")
        self.street=(By.ID,"street")
        self.pincode=(By.ID,"zipcode")
        self.save_button=(By.ID,"btn-save-profile")
        self.next_button=(By.ID,"btn-save-next-profile")
        self.cookies=(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']")
        
    
    def input_details(self):
        #self.browser.find_element(*self.fname).send_keys(fname)
        #self.browser.find_element(*self.lname).send_keys(lname)      
        ph_no= generate_random_phone_number()
        phno=self.browser.find_element(*self.phone_number)
        phno.click()
        phno.clear()
        phno.send_keys(ph_no)
        date_of_birth=create_dob()
        dob=self.browser.find_element(*self.dob)
        dob.clear()
        dob.send_keys(date_of_birth)
        
      
        
   #select nationality from dropdown 
    def select_place_of_birth(self,nationality):
         element=self.browser.find_element(*self.birth_place)
         element.click()
         city_list=Select(element)
         city_list.select_by_visible_text(nationality)
         time.sleep(4)
        
        

    def verify_phone_number(self):
        actions = ActionChains(self.browser)
        actions.move_to_element(self.browser.find_element(*self.verify_phone_button)).perform()
        time.sleep(2)
        self.browser.find_element(*self.verify_phone_button).click()
        time.sleep(3)
        try:
            otp_field=self.browser.find_element(*self.otp_field)
            otp_field.send_keys("8555") 
        except NoSuchElementException:
            print("Otp not received")  
               
        self.browser.find_element(*self.submit_otp).click()
        time.sleep(3)
        confirm=self.browser.find_element(*self.otp_success_confirm)
        self.browser.execute_script("arguments[0].click();", confirm)
        time.sleep(2)


    def upload_files(self,idproof,addressproof):
         self.browser.find_element(*self.id_proof).send_keys(idproof)
         self.browser.find_element(*self.address_proof).send_keys(addressproof)

    def location_details(self,country_name,state_name,city_name,flat_number,street,zip):
         # Wait for country dropdown to be present and select country by visible text
            select_country = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.country)
            )
            try:
               country_dropdown = Select(select_country)
               time.sleep(3)
               country_dropdown.select_by_visible_text(country_name)
            except NoSuchElementException:
               select_country=self.browser.find_element(self.country)    
            
            # Wait for state dropdown to be present and select state by visible text
            select_state = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.state)
            )
            try: 
               state_dropdown = Select(select_state)
               time.sleep(5)
               state_dropdown.select_by_visible_text(state_name)
            except NoSuchElementException:
               select_state=self.browser.find_element(self.state)        

            # Wait for city dropdown to be present and select city by visible text
            select_city = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.city)
            )
            try:
                city_dropdown = Select(select_city)
                time.sleep(5)
                city_dropdown.select_by_visible_text(city_name)
            except NoSuchElementException:
                select_city=self.browser.find_element(self.city)        

            # Send keys to flat number field
            try:
                flat_number_input = WebDriverWait(self.browser, 10).until(
                 EC.presence_of_element_located(self.flat_number)
                )
                if (flat_number_input):
                  flat_number_input.send_keys(flat_number)
            except TimeoutException:            
              
                self.flat_number=(By.XPATH,"//input[@class='form-control id-location' and @id='formatted_address_1']")
                try:                
                    flat_number_input = WebDriverWait(self.browser, 10).until(
                    EC.presence_of_element_located(self.flat_number)
                   )
                    flat_number_input.send_keys(flat_number)   
                except TimeoutException:
                   
                 print("Fallback flat number element not found.") 

            # Send keys to street field
            street_input = WebDriverWait(self.browser, 10).until(
                EC.presence_of_element_located(self.street)
            )
            street_input.send_keys(street)
            try:

            # Send keys to pincode field
                pincode_input = WebDriverWait(self.browser, 10).until(
                EC.presence_of_element_located(self.pincode)
              )
                pincode_input.send_keys(zip)

            except TimeoutException:
                self.pincode=(By.XPATH,"//input[@placeholder='Zip Code/Post code' and @id='postcode']")
                try:                
                    pincode_input = WebDriverWait(self.browser, 10).until(
                    EC.presence_of_element_located(self.pincode)
                   )
                    pincode_input.send_keys(zip)  
                except TimeoutException:
                   
                 print("Fallback pincode element not found.") 


    '''select_country=self.browser.find_element(*self.country)
             country_dropdown=Select(select_country)
         country_dropdown.select_by_visible_text(country_name)
         time.sleep(4)
         select_state=self.browser.find_element(*self.state)
         state_dropdown=Select(select_state)
         state_dropdown.select_by_visible_text(state_name)
         time.sleep(2)
         select_city=self.browser.find_element(*self.city)
         city_dropdown=Select(select_city)
         city_dropdown.select_by_visible_text(city_name)
         self.browser.find_element(*self.flat_number).send_keys(flat_number)
         self.browser.find_element(*self.street).send_keys(street)
         self.browser.find_element(*self.pincode).send_keys(pincode)'''
 
    def accept_cookies(self):
         self.browser.find_element(*self.cookies).click()

    def save_details(self):
        #self.browser.find_element(*self.save_button).click() 
        self.browser.execute_script('$(".btn btn-rounded btn-success mx-1").trigger("click")')

    def go_to_next_page(self):
        self.browser.find_element(*self.next_button).click()   

    def go_to_next_page(self):
       # self.browser.find_element(*self.next_button).click()    btn btn-rounded btn-warning float-end mx-1 btn-next 
        self.browser.execute_script('$(".btn btn-rounded btn-warning float-end mx-1 btn-next").trigger("click")')
    def navigates_to_profile(self,url):
        self.browser.get(url)

    def pop_up_ok(self):
         self.browser.execute_script('$(".swal-button--confirm").trigger("click")') # Click ok on popup
         time.sleep(2)     