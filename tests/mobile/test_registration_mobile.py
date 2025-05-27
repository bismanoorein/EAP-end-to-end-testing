import time
from selenium.webdriver.common.by import By
from pages.mobile.register_page_mobile import RegisterMobile
from utilities.driverbasetest import BaseTest
from utilities.util import generate_email_with_time_stamp, generate_password
from selenium.common.exceptions import NoSuchElementException



class TestRegisteration(BaseTest):
   
   def test_user_registration_with_all_fields_mobile(self):  
      signup=RegisterMobile(self.browser)
      #signup.go_to_url("https://test.estateagentpower.com/register")
      signup.open_page("register")
      time.sleep(3)

      agent_account=False  
      new_email=generate_email_with_time_stamp()  
      # password= generate_password(8)
      password= "Auto123@"

      signup.open_signup_form()
      signup.submit_signup_form(new_email,password)
      signup.set_flag()
      signup.assert_otp_screen()
      signup.append_test_json_file(new_email,password,agent_account)



   def test_register_as_agent_with_all_fields(self):  
      signup=RegisterMobile(self.browser)
      signup.go_to_url("https://test.estateagentpower.com/register")
      time.sleep(3)
      agent_account=True  
      new_email=generate_email_with_time_stamp() 

      #modify email id for agent registration
      parts = new_email.split('@')         
      base_email = parts[0] 
      new_email = f"{base_email}+Agent@gmail.com" 

      # password= generate_password(8)
      password= "Auto123@"

      signup.open_signup_form()
      signup.select_agent()
      signup.accept_agency()
      signup.submit_signup_form(new_email,password)
      signup.set_flag()

      signup.assert_otp_screen()
      
      signup.append_test_json_file(new_email,password,agent_account)   
      
       