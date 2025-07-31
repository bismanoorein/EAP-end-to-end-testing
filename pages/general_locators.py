from selenium.webdriver.common.by import By

class General_Locators:
    # Signup form Locators for web
    _email_input = (By.ID, "email_login")
    password_input = (By.ID, "password")
    login_button = (By.ID, "btnFetch")
    first_name = (By.ID, "fname")
    last_name = (By.ID, "lname")
    email = (By.ID, "email2") 
    email_ref=(By.ID,"email")  
    password_new = (By.ID, "new_password")
    password_ref = (By.ID, "password")
    password_confirm = (By.ID, "password_confirmation")
    password_confirm_ref = (By.ID, "password_confirmation")
    terms =(By.XPATH, "//input[@id='check' and  @class='form-check-input']")
    terms_referral=(By.ID,"check")
    auto_flag=(By.XPATH,"//input[@id='auto']")    
    agent=(By.XPATH,"//div//input[@id='agent']")
    cookies=(By.XPATH,"//div/button[@id='cookie-consent-accept']")



     # Signup form Locators for mobile     
    first_name_mob = (By.ID, "firstName")
    last_name_mob = (By.ID, "lastName")
    email_mob = (By.ID, "email") 
    register_button=(By.XPATH,"//div//button[@type='submit' and @id='btn-register']")   
    password_mob = (By.ID, "password")    
    terms_mob =(By.ID,"terms") 
    auto_flag=(By.XPATH,"//input[@id='auto']")    
    agent_mob=(By.XPATH,"//div//li//button[@class='nav-link' and @data-role='AGENT']")
    accept_agency_checkbox=(By.XPATH,"//div//input[@id='represent_agency']")
    otp_screen=(By.XPATH,"//div//p//span[@id='user-email-span']")



    #  Sign in Locators for mobile
    continue_with_email=(By.XPATH,"//div//button[normalize-space()='Continue with Email']")
    email = (By.XPATH, "//div//input[@name='email' and @id='email']")
    password = (By.XPATH, "//div//input[@name='password' and @id='password']")
    
    login_button = (By.XPATH, "//div//button[@type='submit' and @id='btn-login']")
    my_name=(By.XPATH,"//div//h2[@class='text-warning']")
    error=(By.XPATH,"//div//p[@class='alert alert-danger']")
    
#     my_acc=(By.LINK_TEXT,"My Account")
#     my_name=(By.XPATH,"//div//h2[@class='text-warning']")
#     my_popup=(By.XPATH,"//div//h5[@class='modal-title text-warning']")
#     invalid_message=(By.XPATH,"//p[@class='signin-form-errors']")
#     gmail_icon=(By.XPATH,"//a[@href='https://test.estateagentpower.com/login/google']")
#     input_email_field=(By.ID,"identifierId")
#     next_button=(By.XPATH,"//*[@id='identifierNext']/div/button/span")
#     gmail_id=(By.XPATH,"//div[@class='Xb9hP']//*[@type='email']")
#     next_button=(By.XPATH,"//*[normalize-space(.)='Next']")
#     gmail_password=(By.XPATH,"//div[@class='Xb9hP']//*[@type='password']")
#     error_msg=(By.XPATH,"//div//p[@class='signin-form-errors']")
     

     # Search page Locators

     # Locators
    search_box = (By.ID, "search_city")
    search_icon = (By.ID, "search_button")
    property_type=(By.XPATH,"//div//select[@class='form-select form-select-sm' and @id='filter_listing_type']")
    