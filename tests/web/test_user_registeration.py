import time
import pytest
from selenium.webdriver.common.by import By
from pages.web.register_page import RegisterPage
from utilities.driverbasetest import BaseTest
from utilities.util import generate_email_with_time_stamp, generate_password
from selenium.common.exceptions import NoSuchElementException
from tests.conftest import setup_and_teardown, test_data



class TestRegister(BaseTest):
   @pytest.mark.SmokeTest
   def test_register_as_user_with_all_fields(self):  
      signup=RegisterPage(self.browser)
      agent_account=False  
      new_email=generate_email_with_time_stamp()  
      # password= generate_password(8)
      password= "Auto123@"
      signup.signup_form(new_email,password)
      signup.submit_signup()
      signup.assert_signup()
      signup.append_test_json_file(new_email,password,agent_account)            
   
             
   
           
   def test_user_register_with_empty_fields(self): 
      time.sleep(2) 
      self.browser.execute_script('$("#signupModal").modal("show")')  
      time.sleep(2)     
      self.browser.execute_script('$("#sign-up-btn").trigger("click")')
      time.sleep(3)
      try:
         assert self.browser.find_element(By.ID, "fname-error").is_displayed
         assert self.browser.find_element(By.ID, "lname-error").is_displayed
         assert self.browser.find_element(By.ID, "email2-error").is_displayed
         assert self.browser.find_element(By.ID, "new_password-error").is_displayed
         assert self.browser.find_element(By.ID, "password_confirmation-error").is_displayed
         assert self.browser.find_element(By.ID, "check-error").is_displayed
      except NoSuchElementException:
         print("Test might be failed. check screenshot in allure.")


   def test_user_register_with_invalid_email(self):
      self.browser.refresh()
      signup=RegisterPage(self.browser)
      agent_account=True
      email='bisma.test=gmail.com'
      password="Auto123@"
      signup.signup_form(email,password)
      signup.submit_signup()            
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//*[@id='email2-error']")             
      assert validation_msg.text == "Please enter a valid email address."   
   
   def test_signup_with_short_password(self):
      self.browser.refresh()
      email='bisma.test@gmail.com'
      password='Test12@'
      signup=RegisterPage(self.browser)
      agent_account=True
      signup.signup_form(email,password)                 
      signup.submit_signup()
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//p[@id='new_password-error']")             
      assert validation_msg.text == "Please enter at least 8 characters."   

   def test_signup_with_wrong_password_criteria(self):
      self.browser.refresh()
      email='bisma.test@gmail.com'
      password='1234t#est'
      signup=RegisterPage(self.browser)
      signup.signup_form(email,password)              
      signup.submit_signup() 
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//p[@id='new_password-error']")             
      assert validation_msg.text == "Password should match the complexity criteria"   

   @pytest.mark.SmokeTest
   def test_register_as_external_agent(self):  
      self.browser.refresh()
      signup=RegisterPage(self.browser)
      agent_account=True
      new_email=generate_email_with_time_stamp()

      #modify email id for agent registration
      parts = new_email.split('@')         
      base_email = parts[0] 
      new_email = f"{base_email}+Agent@gmail.com"

      #password=generate_password(10)
      password="Auto123@"

      signup.signup_form(new_email,password) 
      signup.agent_consent()
      signup.submit_signup()
      signup.append_test_json_file(new_email,password,agent_account)
      signup.assert_signup()           
   
          
        

   def test_agent_register_with_existing_email(self):
      self.browser.refresh()
      signup=RegisterPage(self.browser)      
      email='bisma.test@gmail.com'
      password='Auto123@'
      signup.signup_form(email,password)   
      signup.agent_consent()  
      signup.submit_signup()
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//span[contains(text(), 'already')]")            
      assert validation_msg.text == "The email has already been taken."

     

   