from selenium.webdriver.common.by import By

class General_Locators:
     # Signup form Locators
    email_input = (By.ID, "email_login")
    password_input = (By.ID, "password")
    login_button = (By.ID, "btnFetch")
    first_name = (By.ID, "fname")
    last_name = (By.ID, "lname")
    email = (By.ID, "email2") 
    email_ref=(By.ID,"email")  
    password = (By.ID, "new_password")
    password_ref = (By.ID, "password")
    password_confirm = (By.ID, "password_confirmation")
    password_confirm_ref = (By.ID, "password_confirmation")
    terms =(By.XPATH, "//input[@id='check' and  @class='form-check-input']")
    terms_referral=(By.ID,"check")
    auto_flag=(By.XPATH,"//input[@id='auto']")
    
    agent=(By.XPATH,"//div//input[@id='agent']")

    cookies=(By.XPATH,"//div/button[@id='cookie-consent-accept']")