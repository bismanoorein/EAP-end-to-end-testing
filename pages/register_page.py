import datetime
import json
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.keys import Keys
from pages.basepage import BasePage
from utilities.util import generate_email_with_time_stamp
from selenium.webdriver.support.ui import WebDriverWait

class RegisterPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait=WebDriverWait(self.browser, 10)
        self.browser = driver
           
       

  # Locators
        self.email_input = (By.ID, "email_login")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "btnFetch")
        self.first_name = (By.ID, "fname")
        self.last_name = (By.ID, "lname")
        self.email = (By.ID, "email2") 
        self.email_ref=(By.ID,"email")  
        self.password = (By.ID, "new_password")
        self.password_ref = (By.ID, "password")
        self.password_confirm = (By.ID, "password_confirmation")
        self.password_confirm_ref = (By.ID, "password_confirmation")
        self.terms =(By.XPATH, "//input[@id='check' and  @class='form-check-input']")
        self.terms_referral=(By.ID,"check")
        self.auto=(By.XPATH,"//input[@id='auto']")
        self.agent=(By.XPATH,"//div//input[@id='agent']")

        
    # fill the signup form for uSer and Agent      
    def signup_form(self,new_email,password):  
        # wait to load page
        time.sleep(3)
        #self.browser.execute_script('$("#signupModal").modal("show")')    
        self.run_jquery('$("#signupModal").modal("show")') 
        self.enter_firstname()
        self.enter_lastname()
        self.enter_email(new_email)
        self.enter_password(password)
        self.accept_tnc()
        self.set_flag()
        
        # enter user firstname and last name  
    def enter_firstname(self):    
        self.type(self.first_name,Keys.CONTROL+'a')
        self.type(self.first_name,'EAPUSER')  
    
    def enter_lastname(self):      
        self.type(self.last_name,Keys.CONTROL+'a')         
        dt=datetime.datetime.now()
        lastname=dt.strftime("%B")
        self.type(self.last_name,lastname)                 

    def enter_email(self,email):    
        # enter  email ID, password and confirm password
        self.type(self.email,Keys.CONTROL+'a')
        self.type(self.email,email)

    def enter_password(self,password):    
        self.type(self.password,Keys.CONTROL+'a')
        self.type(self.password,password) 
        self.type(self.password_confirm,password)

       
    def accept_tnc(self):
         # accept terms and conditions    
        self.click(self.terms)

    def agent_consent(self):
        # check if user is external agent
        self.click(self.agent)
    
    def set_flag(self): 
        # set verification email id flag to 1
        auto=self.browser.find_element(By.XPATH,"//input[@id='auto']")
        self.browser.execute_script("arguments[0].setAttribute('value', 'YES')", auto)

                 
        # Click signup button to submit form    
    def submit_signup(self):      
        self.run_jquery('$("#sign-up-btn").trigger("click")')
        # wait to submit form successfully
        time.sleep(3)
         
    # add entry in test.json file fow login details
    def assert_signup(self):
       sucsmsg= self.browser.find_element(By.XPATH,"//p[@class='form-success signUp-success' and @id='signUp-success']")
       textmsg=sucsmsg.text    
       print("You have registered with EAP succefully:",textmsg)
       time.sleep(2)   
       assert sucsmsg.is_displayed()    
    
    def append_test_json_file(self, email,password,agent_account):            
        new_valid_login =  {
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
        if agent_account==True:        
            data['valid_agent_logindetails'].append(new_valid_login)            
        else:
            data['valid_logindetails'].append(new_valid_login)    

                # Write updated data back to JSON
        with open('configurations/test.json', 'w') as file:                
                json.dump(data, file, indent=4)

     #  signup form for Referral agent
    
    
    # def go_to_referral_page(self):
    #     current_url = self.browser.current_url
    #     breakpoint()
    #     target_url = current_url.rstrip('/') + "/auser/register"

    #     if current_url != target_url:
    #       self.browser.get(target_url)
    #       time.sleep(3)  # Replace with WebDriver wait if possible
    #     else:
    #      print("Already on the target URL. Skipping navigation.")  

    #  signup form for Referral agent
    def signup_form_referral(self,email,password):                
        self.browser.find_element(*self.first_name).send_keys(Keys.CONTROL+'a')       
        self.browser.find_element(*self.first_name).send_keys("FirstName")     
        time.sleep(1) 
        self.browser.find_element(*self.first_name).send_keys(Keys.CONTROL+'a') 
        self.browser.find_element(*self.last_name).send_keys("LastName")    
                     
        
        time.sleep(1)
        self.browser.find_element(*self.first_name).send_keys(Keys.CONTROL+'a') 
        self.browser.find_element(*self.email_ref).send_keys(email)
        self.browser.find_element(*self.first_name).send_keys(Keys.CONTROL+'a') 
        self.browser.find_element(*self.password_ref).send_keys(password) 
        self.browser.find_element(*self.first_name).send_keys(Keys.CONTROL+'a')       
        self.browser.find_element(*self.password_confirm_ref).send_keys(password)
        time.sleep(2)
        
        self.browser.find_element(*self.terms_referral).click()
        
            
        auto=self.browser.find_element(By.XPATH,"//input[@id='auto']")
        self.browser.execute_script("arguments[0].setAttribute('value', 'YES')", auto)


        max_retries = 3  # Number of retries for captcha failure
        retries = 0
        self.browser.execute_script('$("#btn-register").trigger("click")')
        time.sleep(3)
        while retries < max_retries:
         try:
            sucsmsg = self.browser.find_element(By.XPATH, "//*[@class='alert alert-success']")
            if sucsmsg.is_displayed():
                textmsg = sucsmsg.text
                        # Assert success message is displayed
                assert sucsmsg.is_displayed()
                print("Registration successful:", textmsg)                
                if textmsg:
                          #  Make entry in json file as referral agent
                    new_valid_login =  {
                                'email_address': email,
                                'password': 'Auto123@'
                                            }
                    
                            # Load existing data from JSON
                    try:
                                with open('configurations/test.json', 'r') as file:
                                    data = json.load(file)
                    except FileNotFoundError:            
                                data = {
                                "valid_logindetails": []
                        
                                }
                    data['valid_referral_logindetails'].append(new_valid_login)    

                            # Write updated data back to JSON
                    with open('configurations/test.json', 'w') as file:            
                                json.dump(data, file, indent=4)
                    break        
                                        
         except NoSuchElementException:
                try:
                   captcha_error = self.browser.find_element(By.XPATH, "//div[@id='error-message']//*[@class='alert alert-danger']")
                   if captcha_error.is_displayed():
                        print("Captcha error detected, retrying...")
                        retries += 1
                        self.browser.execute_script('$("#btn").trigger("click")')  # Retry clicking the button
                        time.sleep(3)
                        continue  # Retry loop
                except NoSuchElementException:
                            print("No captcha error detected, ending retries.")
                            break  # No captcha error found, stop retrying
        else:
                   print("Max retries reached, captcha error couldn't be bypassed")             
                 
             
         
    