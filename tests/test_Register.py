from datetime import datetime
import time
import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from tests.driverbasetest import BaseTest
from utilities.util import generate_email_with_time_stamp



class TestRegister(BaseTest):
   @pytest.mark.order(1)
   def test_register_as_user_with_all_fields(self):  
      signup=RegisterPage(self.browser)
      agent_account=False  
      new_email=generate_email_with_time_stamp()  
      password='Auto123@' 
      signup.signup_form(agent_account,new_email,password)
      signup.append_test_json_file(agent_account,new_email,password)
            
   
      #asserting that the browser title is correct
      title= self.browser.title
      print(title)
      time.sleep(5)
      sucsmsg= self.browser.find_element(By.XPATH,"//p[@class='form-success signUp-success' and @id='signUp-success']")
      textmsg=sucsmsg.text         
      
      print("You have registered with EAP succefully:",textmsg)
      time.sleep(2)
      
      # Assert
      assert sucsmsg.is_displayed()
      time.sleep(3)
       
   @pytest.mark.order(2)
   def test_register_as_external_agent(self):  
      signup=RegisterPage(self.browser)
      agent_account=True
      new_email=generate_email_with_time_stamp()
      password='Auto123@'
      signup.signup_form(agent_account,new_email,password) 
      signup.append_test_json_file(new_email,password,agent_account)           
   
      #asserting that the browser title is correct
      title= self.browser.title
      print(title)
      time.sleep(5)
      sucsmsg= self.browser.find_element(By.XPATH,"//p[@class='form-success signUp-success' and @id='signUp-success']")
      textmsg=sucsmsg.text        
      
      print("You have registered with EAP succefully:",textmsg)      
      # Assert
      assert sucsmsg.is_displayed()
      time.sleep(3)
   
   
   @pytest.mark.order(3)
   def test_register_as_referral(self):  
      signup=RegisterPage(self.browser)
      new_email=generate_email_with_time_stamp()
      parts = new_email.split('@')    
                
      base_email = parts[0]  # The part before '+'
        # Check if the second part contains numbers
      new_email = f"{base_email}+referral@gmail.com"
      password='Auto123@'
      signup.signup_form_refrral(new_email,password)    
      signup.append_test_json_file(new_email,password)    
      time.sleep(5)       
   
           




   def test_register_with_empty_fields(self): 
      time.sleep(2) 
      self.browser.execute_script('$("#signupModal").modal("show")')  
      time.sleep(2)     
      self.browser.execute_script('$("#sign-up-btn").trigger("click")')
      time.sleep(3)
      assert self.browser.find_element(By.ID, "fname-error").is_displayed
      assert self.browser.find_element(By.ID, "lname-error").is_displayed
      assert self.browser.find_element(By.ID, "email2-error").is_displayed
      assert self.browser.find_element(By.ID, "new_password-error").is_displayed
      assert self.browser.find_element(By.ID, "password_confirmation-error").is_displayed
      assert self.browser.find_element(By.ID, "check-error").is_displayed


   def test_auser_register_with_empty_field(self):
      signup_url=self.browser.current_url +"auser/register" 
      self.browser.get(signup_url)
      self.browser.execute_script('$("#signupModal").modal("show")')       
      self.browser.execute_script('$("#btn-register").trigger("click")')
      time.sleep(3)
      assert self.browser.find_element(By.ID, "fname-error").is_displayed
      assert self.browser.find_element(By.ID, "lname-error").is_displayed
      assert self.browser.find_element(By.ID, "email-error").is_displayed
      assert self.browser.find_element(By.ID, "password-error").is_displayed
      assert self.browser.find_element(By.ID, "password_confirmation-error").is_displayed
      assert self.browser.find_element(By.ID, "check-error").is_displayed

   def test_agent_register_with_existing_email(self):
      signup=RegisterPage(self.browser)
      agent_account=True
      email='bisma.test@gmail.com'
      password='Auto123@'
      signup.signup_form(agent_account,email,password)            
   
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//span[contains(text(), 'already')]")
             
      assert validation_msg.text == "The email has already been taken."

   def test_user_register_with_invalid_email(self):
      signup=RegisterPage(self.browser)
      agent_account=True
      email='bisma.test=gmail.com'
      password="Auto123@"
      signup.signup_form(agent_account,email,password)            
   
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//*[@id='email2-error']")             
      assert validation_msg.text == "Please enter a valid email address."   
   
   def test_signup_with_short_password(self):
      email='bisma.test@gmail.com'
      password='Test12@'
      signup=RegisterPage(self.browser)
      agent_account=True
      signup.signup_form(agent_account,email,password)  
                 
   
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//p[@id='new_password-error']")             
      assert validation_msg.text == "Please enter at least 8 characters."   

   def test_signup_with_wrong_password_criteria(self):
      email='bisma.test@gmail.com'
      password='1234t#est'
      signup=RegisterPage(self.browser)
      agent_account=True
      signup.signup_form(agent_account,email,password)  
                 
   
      time.sleep(5)
      validation_msg= self.browser.find_element(By.XPATH,"//p[@id='new_password-error']")             
      assert validation_msg.text == "Password should match the complexity criteria"      

   