import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException,ElementClickInterceptedException,TimeoutException

from pages.basepage import BasePage


class LoginPage(BasePage):
    def __init__(self, driver):
        self.browser = driver
        self.wait = WebDriverWait(self.browser, 10)       
    
        # Locators
        self.email_input = (By.ID, "email_login")
        self.email_input_ref = (By.ID, "email")
        self.password_input = (By.ID, "password")
        self.password_input_ref = (By.ID, "password")
        self.login_button = (By.XPATH, "//div[@id='addloginbtn']//button[@type='button']")
        self.login_button_ref = (By.ID, "btn-login")
        self.my_acc=(By.LINK_TEXT,"My Account")
        self.my_name=(By.XPATH,"//div//h2[@class='text-warning']")
        self.my_popup=(By.XPATH,"//div//h5[@class='modal-title text-warning']")
        self.invalid_message=(By.XPATH,"//p[@class='signin-form-errors']")
        self.gmail_icon=(By.XPATH,"//a[@href='https://test.estateagentpower.com/login/google']")
        self.input_email_field=(By.ID,"identifierId")
        self.next_button=(By.XPATH,"//*[@id='identifierNext']/div/button/span")
        self.gmail_id=(By.XPATH,"//div[@class='Xb9hP']//*[@type='email']")
        self.next_button=(By.XPATH,"//*[normalize-space(.)='Next']")
        self.gmail_password=(By.XPATH,"//div[@class='Xb9hP']//*[@type='password']")
        self.error_msg=(By.XPATH,"//div//p[@class='signin-form-errors']")
        self.heading=(By.XPATH,"//div//p[@class='sub-heading']")

     
    
    def login(self, email_address, password):
        time.sleep(3)        
        self.browser.execute_script('$("#loginModal").modal("show")')   
        self.wait_for_element(self.email_input)     
        self.type(self.email_input, email_address)  
        self.type(self.password_input, password)
      
        # enter_email=self.browser.find_element(*self.email_input)
        # enter_email.send_keys(Keys.CONTROL + 'a')
        # enter_email.send_keys(email_address)
        # self.browser.find_element(*self.password_input).send_keys(password)
        # time.sleep(2)
        self.click(self.login_button)       
        time.sleep(3)                    
        self.browser.execute_script('$("#btnFetch").trigger("click")')  
        try:
            self.browser.find_element(*self.my_acc).is_displayed()  
            time.sleep(2)          
        except NoSuchElementException:
            print(" User not Logged in")
        except ElementClickInterceptedException:
            print(" User has notified by pop-up")    


   
    def login_referral(self, email_address, password):        
        signin_url=self.browser.current_url +"auser/login"         
        self.go_to_url(signin_url)

        self.wait_for_element(self.heading) 
        print("Login page is displayed")   
        # self.browser.execute_script('$("#loginModal").modal("show")')
        self.wait.until(EC.presence_of_element_located((self.email_input_ref)))

        self.type(self.email_input_ref, email_address)  
        self.type(self.password_input_ref, password)
       
        self.click(self.login_button_ref)
        time.sleep(3)                     
        self.browser.execute_script('$("#btn-login").trigger("click")')  
        try:
            title=self.browser.title
            if title == "Estate Agent Power | Dashboard":
              print("Title is correct!")
            else:
               error_message=self.browser.find_element(By.XPATH,"//div[@id='error-message']//div[@class='alert alert-danger']")
               error_message=error_message.text
               print(error_message)   
        except NoSuchElementException:
            error_message=self.browser.find_element(By.XPATH,"//div[@id='error-message']//div[@class='alert alert-danger']")
            error_message=error_message.text
            print(error_message)
    
    def retrieve_success_message(self):
          try:
            # Wait for the element to be present and visible  
            time.sleep(2)                       
            success_login = self.browser.find_element(*self.my_acc).is_displayed()
            if success_login:
                return success_login
            else:
                success_login_mobile=self.browser.find_element(*self.my_popup).is_displayed()
                return success_login_mobile
            
          
          except NoSuchElementException:
                print("NoSuchElementException: Element not found.")
                try:
                    self.browser.execute_script('$("#btnFetch").trigger("click")')  
                    login_failed_msg=WebDriverWait(self.browser,10).until(EC.invisibility_of_element(self.error_msg))
                    message=login_failed_msg.text
                    print(message)
                    return False
                except TimeoutException:
                    print("TimeoutException: Element not found.")
                    return False
               

    def retrieve_validation_error_message(self):
        return WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((self.invalid_message))).is_displayed()
        
    def login_with_gmail(self, email_address):  
        self.browser.execute_script('$("#loginModal").modal("show")') 
        gmail=self.browser.find_element(*self.gmail_icon)
        gmail.click()
        self.browser.find_element(*self.gmail_id).send_keys(email_address)
        self.browser.find_element(*self.next_button).click()
        self.browser.find_element(*self.gmail_password).send_keys("Automation")





