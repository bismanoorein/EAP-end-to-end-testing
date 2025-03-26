import datetime
import json
import os
from pages.basepage import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from pages.general_locators import General_Locators


class Signup(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators=General_Locators()
        self.wait = WebDriverWait(self.browser, 10)


    def signup(self):
        self.run_jquery('$("#signupModal").modal("show")')     

    def enter_user_name(self):    
        # enter user firstname and last name  
        self.type(self.locators.first_name,Keys.CONTROL+'a')
        self.type(self.locators.first_name,"EAPUSER") 
        self.type(self.locators.last_name,Keys.CONTROL+'a') 
        dt=datetime.datetime.now()
        lastname=dt.strftime("%B")
        self.type(self.locators.first_name,lastname)                 
        
    def enter_email(self,email):
        # enter  email ID, password and confirm password
        self.type(self.locators.email,Keys.CONTROL+'a')
        self.type(self.locators.email,email) 

    def enter_password(self,password):     
        self.type(self.locators.password,Keys.CONTROL+'a')
        self.type(self.locators.password,password) 
    
    def confrim_password(self,password):
        self.type(self.locators.password_confirm,Keys.CONTROL+'a')
        self.type(self.locators.password_confirm,password) 

         # accept terms and conditions    
        self.browser.find_element(*self.terms).click()

    def check_agent(self,agent_account):
        # check if user is external agent
        if agent_account:
            self.browser.find_element(*self.agent).click()

        # set verification email id flag to 1
        auto=self.wait(self.locators.auto_flag)
        self.run_jquery("arguments[0].setAttribute('value', 'YES')", auto)
    
    def submit_signup_form(self):              
        # Click signup button to submit form          
        self.browser.execute_script('$("#sign-up-btn").trigger("click")')

         
        
    def assert_signup(self):
       sucsmsg= self.browser.find_element(By.XPATH,"//p[@class='form-success signUp-success' and @id='signUp-success']")
       textmsg=sucsmsg.text    
       print("You have registered with EAP succefully:",textmsg)
         
       assert sucsmsg.is_displayed()    
    # add entry in test.json file fow login details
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
    
    
    def go_to_referral_page(self):
        current_url = self.browser.current_url
        target_url = current_url.rstrip('/') + "/auser/register"

        if current_url != target_url:
          self.browser.get(current_url)
          time.sleep(3)  # Replace with WebDriver wait if possible
        else:
         print("Already on the target URL. Skipping navigation.")  

    #  signup form for Referral agent
    def signup_form_referral(self,email,password):                
        #self.browser.execute_script('$("#loginModal").modal("show")')
        #self.browser.execute_script('$("#signupModal").modal("show")') 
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
                 
             
         
    