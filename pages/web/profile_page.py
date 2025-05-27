
import json
import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.common.exceptions import NoSuchElementException
from pages.basepage import BasePage
from utilities.util import create_dob,generate_random_phone_number
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import ElementNotInteractableException

class ProfilePage(BasePage):
    def __init__(self, driver):
        self.browser = driver
        self.wait=WebDriverWait(self.browser, 10)               

        # Locators
        self.fname = (By.ID, "first_name")
        self.lname = (By.ID, "last_name")
        self.phone_number = (By.ID, "phone_number")
        self.verify_phone_button=(By.ID, "verify_button")
        self.otp_field=(By.ID, "otp")
        self.submit_otp=(By.ID, "submit_otp_button")
        self.otp_success_confirm=(By.XPATH,"//div[@class='swal-modal']//button[@class='swal-button swal-button--confirm' ]")
        self.dob=(By.XPATH,"//div//*[@class='form-control date-input id-input flatpickr-input' and @placeholder='dd-mm-yyyy']")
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
        self.save_button=(By.XPATH,"//span[@id='btn-save-profile']")
        self.next_button=(By.XPATH,"//span[@id='btn-save-next-profile']")
        self.cookies=(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']")
        self.company_name=(By.XPATH,"//div//input[@id='company_name']")
        self.company_country=(By.XPATH,"//div//select[@id='company_country']")
        self.company_address=(By.XPATH,"//div//input[@id='company_address']")
        self.company_consent=(By.XPATH,"//div//input[@id='consent_for_company']")
        self.verification_pop_up=(By.XPATH,"//div[@class='modal fade show']")
        self.alert_pop_up=(By.XPATH,"//div[@class='modal-header']//h5[@id='Profile-IncompleteModalLabel']")
        self.close_alert=(By.XPATH,"//div[@id='initiateVerificationModal']//div[@class='modal-footer']//button[@class='btn btn-default']")


        
    
    def input_details(self):            
        ph_no= generate_random_phone_number()
        #phno=self.wait_for_element(self.phone_number)
        self.click(self.phone_number)
        #phno.clear()
        self.type(self.phone_number,ph_no)
        date_of_birth=create_dob()
        
        dob=self.wait_for_element(self.dob)
        print(dob)
        self.browser.execute_script('arguments[0].value = "2006-05-13"', dob)
        #self.browser.execute_script('$(".dob-input").val(arguments[0]);',date_of_birth)  
        self.browser.execute_script("$('.date-input').val(arguments[0]);",date_of_birth)
        # date_input = self.browser.find_element(By.ID, "date_of_birth")
        # self.browser.execute_script('arguments[0].value = "2006-05-13"', date_input)       
        # self.browser.execute_script('$("#date_of_birth").val("1989-05-05");')
        # self.browser.execute_script('$(".flatpickr-input").trigger("click");')
        # action= ActionChains(self)
        # action.click(dob).send_keys(date_of_birth)
        # date_input.send_keys(date_of_birth)
        
      
        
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
         time.sleep(1)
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
               #WebDriverWait(self.browser,10).until(EC.element_attribute_to_include(state_dropdown, state_name))

               time.sleep(5)
               state_dropdown.select_by_visible_text(state_name)
            except NoSuchElementException:
               select_state=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.state))        

            # Wait for city dropdown to be present and select city by visible text
            select_city = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.city)
            )
            try:
                city_dropdown = Select(select_city)
                #WebDriverWait(self.browser,10).until(EC.text_to_be_present_in_element(city_dropdown, city_name))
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
              
                self.flat_number=(By.XPATH,"//input[@id='formatted_address_1' and @name='address']")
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


    
    def accept_cookies(self):
         self.browser.find_element(*self.cookies).click()

    def save_details(self):
        save=self.browser.find_element(*self.save_button)
        self.browser.execute_script("arguments[0].click();",save)
        #self.browser.execute_script('$(".btn btn-rounded btn-success mx-1").trigger("click")')

          

    def go_to_next_page(self):
       self.browser.find_element(*self.next_button).click()   
       self.browser.execute_script('$(".btn btn-rounded btn-success mx-1").trigger("click")')

       time.sleep(3)
       try:
           self.browser.execute_script('$("btn btn-rounded btn-warning float-end mx-1 btn-next").trigger("click")')
        
       except NoSuchElementException:        
           print("you are on verifcation Tab")
                 
    def navigates_to_profile(self,url):
        self.browser.get(url)

    def pop_up_ok(self):
         self.browser.execute_script('$(".swal-button--confirm").trigger("click")') # Click ok on popup
         time.sleep(4)   
         self.browser.refresh()
         verification_message=self.browser.find_element(By.XPATH,"//div[@id='verification-part']//p[@class='alert alert-warning']") 
         print(verification_message.text)

    def company_details(self):
        company= WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.company_name)
            )
        company.send_keys('EAP External Agent')
        
        # Select company country name from list
        company_country_name = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.company_country)
            )
        select_country= Select(company_country_name)
        select_country.select_by_visible_text('India')
        company_address_field = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.company_address)
            )
        company_address_field.send_keys('India new delhi')


        company_chkbox = WebDriverWait(self.browser, 10).until(
                EC.visibility_of_element_located(self.company_consent)
            )
        self.browser.execute_script('arguments[0].click()',company_chkbox )


    def handle_pop_up(self):
        #self.browser.switch_to.window(self.browser.window_handles[-1])
        alert=self.browser.find_element(*self.verification_pop_up)        
        if alert:
            assert alert.is_displayed
            print(alert.text)
            dismiss=self.browser.find_element(*self.close_alert)
            dismiss.click()
            self.go_to_basic_details_tab()
    
    
    def initiate_verification(self):
        try:
            veri_model=self.browser.find_element(By.XPATH,"//div//h5[@id='initiateVerificationModalLabel']")  
            if veri_model:
                select_email=self.browser.find_element(By.XPATH,"//input[@id='flexRadioDefault1' and @value='email']")  
                self.browser.execute_script('arguments[0].click()',select_email)
                submit=self.browser.find_element(By.XPATH,"//button[@id='btn-initiate-verification']")
                submit.click()
                time.sleep(6)
                self.pop_up_ok()
                
        except ElementNotInteractableException:
            print("Verifcation is in progress")      

    def navigate_to_agreement(self):
        self.browser.execute_script("if (!window.__cfRLUnblockHandlers) return false; moveToStep(3)")
        self.browser.execute_script('$("#accept_terms").trigger("click")')
        clcik_agrmnt=self.browser.find_element(By.XPATH,"//div//a[@id='btn-sign-agreement' and @class='btn btn-success btn-sm']")
        clcik_agrmnt.click()

                

    def go_to_basic_details_tab(self):
        self.browser.execute_script("if (!window.__cfRLUnblockHandlers) return false; moveToStep(1)")
        

    def check_tab(self):
        tab1=  self.browser.find_element(By.XPATH,"//button//span[@class='bs-stepper-label' and contains(text(),'Basic')]")  
        #tab1=self.browser.find_element(By.XPATH,"//div/p[@class='alert alert-warning' and contains(text(),'identity')]")
        try: 
            print(tab1.text)
            return tab1.text         
        except NoSuchElementException:
           tab2= self.browser.find_element(By.XPATH,"//div//button[@id='basic-details-trigger']")
           return tab2.text
        
    def delete_profile(self,password):
        select_reason=self.browser.find_element(By.XPATH,"//input[@id='radio1']")    
        self.browser.execute_script('arguments[0].click()', select_reason) 
        time.sleep(2)  
        delete_button=  self.browser.find_element(By.XPATH,"//div//button[@class='btn-danger btn check-val']")
        self.browser.execute_script('arguments[0].click()', delete_button)
        time.sleep(2)
        alert_warning=self.browser.find_element(By.XPATH,"//div//button[@class='swal2-confirm swal2-styled swal2-default-outline']")
        alert_warning.click()
        time.sleep(2)
        del_pswrd_input=self.browser.find_element(By.XPATH,"//div//input[@id='ask_del_pwd']")  
        del_pswrd_input.send_keys(password)
        submit_button=self.browser.find_element(By.XPATH,"//div//button[@id='ask_del_pwd_btn']")    
        self.browser.execute_script('arguments[0].click()', submit_button)
        time.sleep(3)


    def delete_test_json_user(self, email,password,agent_account):            
          deleted_user_login =  {
                            'email_address': email,
                            'password': password
                             }
          try:
              with open('configurations/test.json', 'r') as file:
                    data = json.load(file)
          except FileNotFoundError:            
                data = {
                        "valid_logindetails": []    
                        }
           # Append new login details to respective lists of users 
          if agent_account:        
            data['valid_agent_logindetails'].remove(deleted_user_login)            
          else:
            data['valid_logindetails'].remove(deleted_user_login)   

         # Write updated data back to JSON
          with open('configurations/test.json', 'w') as file:
                  json.dump(data, file, indent=4)
       