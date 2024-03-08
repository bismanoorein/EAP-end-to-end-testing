import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import time
import autoit
import os
from selenium.webdriver.common.action_chains import ActionChains 
from seleniumbase import BaseCase
import datetime
from selenium.common.exceptions import NoSuchElementException

# Launch browser and navigate to website
local_url="http://127.0.0.1:8000/"
test_url="https://test.estateagentpower.com/"
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
#driver.get(local_url)
driver.get(test_url)
title=driver.title
print(title)


# Time to wait for loading website
time.sleep(5)

#accept cookies
driver.find_element(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']").click()


# select random option
def random_option(list):
    random_option = random.choice(list)
    print(random_option)
    return random_option

# Wait for the next page to load (adjust the timeout as needed)
time.sleep(5)

def loginTest(username, password):
    driver.execute_script('$("#myModal2").modal("show")')

    element = driver.find_element(By.ID, "email_login")
    element.send_keys(Keys.CONTROL + 'a')
    element.send_keys(username)
    
    time.sleep(3)
    
    element = driver.find_element(By.ID, "password")
    element.send_keys(Keys.CONTROL + 'a')
    time.sleep(3)
    element.send_keys(password)
    
    driver.execute_script('$("#btnFetch").trigger("click")')
    
    # Wait for the next page to load (adjust the timeout as needed)
    time.sleep(5)
    
    try:
        element = driver.find_element(By.CLASS_NAME, "pro-name")
        return True
    except:
        return False

def upload_files(path): 

    
    handle = "[CLASS:#32770; TITLE:Open]"
    autoit.win_wait(handle, 100)
    time.sleep(5)
    autoit.control_set_text(handle, "Edit1",path )
    time.sleep(5)
    autoit.control_click(handle, "Button1")
    time.sleep(10)
    # Click upload to upload image

    # check if it's media tab or document tab
    try:
        id=driver.find_element(By.XPATH,"//button[@type='button' and @id='add_file']")
        id.click()
        #click 
        driver.find_element(By.XPATH,"//button[@type='button' and @id='add_file']").click()
    
    except NoSuchElementException :
       driver.find_element(By.XPATH,"//button[@type='button' and @id='add_documents']").click()
    
    time.sleep(5)
   


def test_addProperty():
    #add property, navigation postfree add link
    #driver.execute_script("window.location.href = 'http://127.0.0.1:8000/property-add/bG9jYXRpb24tdGFi'")
    driver.execute_script("window.location.href='https://test.estateagentpower.com/property-add/bG9jYXRpb24tdGFi'")
    time.sleep(5)

    property_title=driver.execute_script("var items = [\'London\', \'Birmingham\',\'Westminster\', \'Nottingham\',\'Liverpool\',\'Manchester\'];   return items[Math.floor(Math.random()*items.length)];  ")
    
    #*******************************************Location Tab*********************************************************************
    
    # Select property type 
    prop_type=driver.find_element(By.ID,"listing-type-residential")
    prop_type.click()
    element=driver.find_element(By.XPATH,"//input[@type='text' and @aria-label='Text input with segmented dropdown button'][1]")
    element.send_keys(property_title)  # type city name picket from property title randomly
    time.sleep(5)
   
    #slect random address from london
    html_list = driver.find_elements(By.CLASS_NAME,"suggestion-item")
    #html_list=driver.execute_script("document.getElementsByClassName('suggestion-item');")
    
    time.sleep(5)
    
    for item in html_list:
        print(item.text)

    time.sleep(2)
    random_num = random.choice(html_list)    
    driver.execute_script("arguments[0].click();", random_num)
    time.sleep(5) 
   
    #select city from dropdown if not selected
    city_list=Select(driver.find_element(By.NAME,"lstCity"))
    print(city_list.all_selected_options)
    city_list.select_by_value(property_title)
    time.sleep(4)
   
    #navigating to description price tab
    driver.execute_script("getDynamicSection('description-tab','')")
    time.sleep(5) 

    #*********************************************** Description and Price Tab*******************************************************
  
    # Proprty Title by selecting different name of city
    
    time.sleep(5)
    driver.execute_script('$("#txtTitle").trigger("click")')
    #driver.find_element(By.CSS_SELECTOR, "#txtTitle").send_keys(property_title+ " House")   # Property Title
    driver.find_element(By.CSS_SELECTOR, "#txtTitle").send_keys( " Commercial Building  in "+ property_title)   # Property Title
    time.sleep(2)
    driver.find_element(By.ID, "my-summernote3").click()   # Property Description
    driver.find_element(By.ID,"my-summernote3").send_keys("This description will form your property’s opening lines. Please keep the title crisp and attractive. In the description box, tell us about your property and its detailed features.This description will form your property’s opening lines. Please keep the title crisp and attractive. In the description box, tell us about your property and its detailed features.")
    
    select= Select(driver.find_element(By.ID, "hotoffer_text"))   # Select property tuype
    select.select_by_value('New')
        
    
    driver.execute_script('$("#free_hold").trigger("click")')    # Select lease hold/ freehold
    driver.execute_script('$("#yes_shared").trigger("click")')   #select property is shared
    time.sleep(5)
    driver.find_element(By.XPATH,"//input[@id='txt_shared_percentage']").send_keys(80)   # Enter what percentage of shared ownership 
           
    driver.find_element(By.XPATH, "//input[@id='txtPrice']").send_keys("5690") # Max Asking price
    driver.find_element(By.ID, "txtMinimumOfferPrice").send_keys("5000")       # Minimum offer price
    
    driver.execute_script('$("#pltfrms_listed_no").trigger("click")')   # Answer if the property listed only on  EAP ?
    driver.execute_script('$("#auto_accept_offer").trigger("click")')   # marck checkbox for  accepting offer that are greater than minimum offer price
    driver.execute_script("getDynamicSection('listing-tab','')")        # navigating to listing tab
    time.sleep(5)
      
       
    #*****************************************************Listing page**************************************************************

    select= Select(driver.find_element(By.ID, "lstStructureType"))   # Select house tuype
    select.select_by_value('1')  # Select house 
    
    driver.find_element(By.ID, "txtSizeNumber").send_keys("100")     # Carpet house area
    
    select= Select(driver.find_element(By.ID, "lstYear"))   # Select year 2023
    select.select_by_value('2023')
   
    select= Select(driver.find_element(By.ID, "txtBedrooms"))   # Select bedrooms
    select.select_by_value('5')
    
    select= Select(driver.find_element(By.ID, "txtBathrooms"))   # Select bathrooms
    select.select_by_value('5')
    dt=datetime.date.today()
       
    fromat_date=datetime.date.strftime(dt,"%d%m%Y")
    driver.find_element(By.XPATH, "//*[@name=\"txtAvailableDate\"]").send_keys(fromat_date)   # Select handover date
    
    driver.execute_script('$("#btn-property-visit-modal").trigger("click")')    # Property visit slots available
    time.sleep(3)
    driver.execute_script('$("input[name^=\'start_time\']").val("11:00")')    
    time.sleep(3)
    driver.execute_script('$("input[name^=\'end_time\']").val("15:00")')
    time.sleep(3)
    
    driver.find_element(By.XPATH,"//div[@class='copy-days']//input[@value='SUNDAY']").click()    # mark checkbox sunday for same slot availablity
    driver.execute_script('$("#btn-save-slots").trigger("click")')  # save slots
      
    driver.execute_script('$(".swal-button--confirm").trigger("click")') # Click ok on popup
    time.sleep(2)
    driver.execute_script('$(".swal-button--confirm").trigger("click")')
    driver.find_element(By.CSS_SELECTOR,"#slotsModal .btn-close").click()  # close property visit model
    time.sleep(5)
    driver.execute_script("getDynamicSection('media-tab','')")  # navigate to media tab

    #******************************************** Media tab***************************************************************************
    time.sleep(3)
    driver.execute_script('$("#upload_imagebtn").trigger("click")')
    time.sleep(2)
    # open dialog box and upload image
    
    
    action = ActionChains(driver)
    dropzonne= driver.find_element(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")
    action.click(dropzonne).perform()
    
    img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\image1.jpg') # image to be uploaded
    upload_files(img_path1)

   
    try:
        
        check_image= driver.find_elements(By.XPATH,"//span[@class='close upload-img-close']")
        if check_image:
            print("Image uploaded successfully")
            time.sleep(5)
            driver.execute_script('$(".btn-cus-pad").trigger("click")') # Click close on popup
    except NoSuchElementException:
         print("Image not uploaded successfully")   


   
    time.sleep(4)
    #navigate to amenities tab
    driver.execute_script("getDynamicSection('amenities-tab','')")

    #******************************************************amenities tab****************************************************************
    driver.execute_script("if (!window.__cfRLUnblockHandlers) return false; getDynamicSection('amenities-tab','tab',event)")

    time.sleep(5)
    checkboxes = driver.find_elements(By.ID, "amenities_list")
    random_checkbox = random.choice(checkboxes)
    driver.execute_script("arguments[0].checked = true;", random_checkbox)
    
    #random_num = random.choice(amenity)
    #random_num.click()  
    driver.execute_script("getDynamicSection('yield-tab','')")
    time.sleep(2)
    driver.find_element(By.XPATH,"//input[@class='yield']").click()
    driver.find_element(By.XPATH,"//input[@id='yield_value']").send_keys(5)
    time.sleep(3)
    driver.execute_script("getDynamicSection('docs-tab','')")
    time.sleep(7)
    
    #*************************************** Property  documents*****************************************************************
       
     
    # upload land regitry doc
    driver.find_element(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='MQ==']").click()
    time.sleep(3) 
    dropzone = driver.find_element(By.ID, 'myuploadDocuments')
    driver.execute_script("arguments[0].click();", dropzone)
            
     
    time.sleep(3)
    path_landrgstry= os.path.abspath(r'C:\\Users\\dell\\VSCode\\land.png') # file to be uploaded
    upload_files(path_landrgstry)
    time.sleep(3)
    driver.execute_script('$(".btn-cus-pad").trigger("click")') # Click close on popup

    #upload envirnoment doc
     
    driver.find_element(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='Mw==']").click()
     
    time.sleep(3)
    dropzone = driver.find_element(By.ID, 'myuploadDocuments')
    driver.execute_script("arguments[0].click();", dropzone)
       
    time.sleep(5)
    path_env= os.path.abspath(r'C:\\Users\\dell\\VSCode\\env.png') # file to be uploaded
    upload_files(path_env)
    
    time.sleep(3)
    driver.execute_script('$(".btn-cus-pad").trigger("click")') # Click close on popup
    time.sleep(3)

    # upload local authority
    element =driver.find_element(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='NQ==']")
    element.click()
    dropzone = driver.find_element(By.ID, 'myuploadDocuments')
    #dropzone=driver.find_element(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable dz-started' and @id='myuploadDocuments']")
    driver.execute_script("arguments[0].click();", dropzone)
        
     
    time.sleep(5)
     

    path_local= os.path.abspath(r'C:\\Users\\dell\\VSCode\\local.JPG') # file to be uploaded
    upload_files(path_local)
    time.sleep(3)
    driver.execute_script('$(".btn-cus-pad").trigger("click")') # Click close on popup
    time.sleep(3)

   
    
    # navigate to EAP package page
    driver.execute_script("getDynamicSection('package-tab','')")
    time.sleep(2)

    #************************************************ EAP Package tab*******************************************************************
    driver.find_element(By.XPATH,"//input[@id='percent_sign']").send_keys("5")
    driver.find_element(By.XPATH,"//span[@class='label-text']").click()
    driver.execute_script("getDynamicSection('preview-tab','')")
    
    time.sleep(10)

    agreement=driver.find_element(By.XPATH,"//a[@class='btn btn-warning btn-rounded m-2 float-end']")
     #action.click(agreement).perform()
    driver.execute_script("arguments[0].click();", agreement)
    driver.find_element(By.XPATH,"//button[@type='submit']")


def test_edit_drafted_property():
     
     driver.execute_script("window.location.href = 'https://test.estateagentpower.com/properties/my-properties'")
    
     driver.get('https://test.estateagentpower.com/property-edit/london-house-15')
     
     time.sleep(5)
     
     driver.execute_script("if (!window.__cfRLUnblockHandlers) return false; getDynamicSection('docs-tab','tab',event)")
     time.sleep(6)
    
    # upload property  documents
       
     # upload local authority
    
     element =driver.find_element(By.XPATH,"//div[@class='btn btn-primary mt-1 float-end upload_document' and @data-type='NA==']")
     element.click()
     dropzone = driver.find_element(By.ID, 'myuploadDocuments')
     #dropzone=driver.find_element(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable dz-started' and @id='myuploadDocuments']")
     driver.execute_script("arguments[0].click();", dropzone)
        
     
     time.sleep(5)
     
     path_local= os.path.abspath(r'C:\\Users\\dell\\VSCode\\local.JPG') # file to be uploaded
     upload_files(path_local)
     time.sleep(3)

     # upload land regitry doc
    
     driver.find_element(By.XPATH,"//div[@class='btn btn-primary mt-1 float-end upload_document' and @data-type='MQ==']//span[@class='upload-icon upload_document']").click()
     time.sleep(3) 
     dropzone = driver.find_element(By.ID, 'myuploadDocuments')
     driver.execute_script("arguments[0].click();", dropzone)
            
     
     time.sleep(3)
     path_landrgstry= os.path.abspath(r'C:\\Users\\dell\\VSCode\\land.png') # file to be uploaded
     upload_files(path_landrgstry)
     time.sleep(3)
    
     #upload envirnoment doc
     
     driver.find_element(By.XPATH,"//div[@class='btn btn-primary mt-1 float-end upload_document' and @data-type='Mw==']").click()
     
     time.sleep(3)
     dropzone = driver.find_element(By.ID, 'myuploadDocuments')
     driver.execute_script("arguments[0].click();", dropzone)
       
     time.sleep(5)
     path_env= os.path.abspath(r'C:\\Users\\dell\\VSCode\\env.png') # file to be uploaded
     upload_files(path_env)
     time.sleep(10)
              
        
    
     # navigate to EAP package page
     driver.execute_script("getDynamicSection('package-tab','')")
     time.sleep(2)
     driver.find_element(By.XPATH,"//input[@id='percent_sign']").send_keys("5")
     driver.find_element(By.XPATH,"//span[@class='label-text']").click()
     driver.execute_script("getDynamicSection('preview-tab','')")
     time.sleep(10)
     agreement=driver.find_element(By.XPATH,"//a[@class='btn btn-warning btn-rounded m-2 float-end']")
     driver.execute_script("arguments[0].click();", agreement)
     time.sleep(5)
     #driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
     var=1
     
     
     '''
     
     # Upload image on media tab
     
     img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\image.jpg') # image to be uploaded
     
     driver.find_element(By.ID,"upload_imagebtn").click() # click upload button
     time.sleep(1)
     driver.find_element(By.XPATH,"//a[@class='btn btn-warning btn-rounded m-2 float-end']").click()   

     action = ActionChains(driver)

     dropzonne= driver.find_element(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")
     action.click(dropzonne).perform() 
     
     time.sleep(5)

     # handle system browser
     handle = "[CLASS:#32770; TITLE:Open]"
     autoit.win_wait(handle, 60)
     autoit.control_set_text(handle, "Edit1", "C:\\Users\\dell\\VSCode\\image.jpg")
     time.sleep(3)
     autoit.control_click(handle, "Button1")
     time.sleep(3)

     # Click upload to upload image
     driver.find_element(By.XPATH,"//button[@type='button' and @id='add_file']").click()
     time.sleep(10)'''
  
          
def test_sign_up():
    driver.maximize_window()
    time.sleep(5)
    driver.execute_script('$("#myModal2").modal("show")')
    driver.find_element(By.ID,"LoginToRegModal").click()

 #filling in the form
    first_name = driver.find_element(By.ID, "fname")
    first_name.send_keys("FirstName")
 
    last_name = driver.find_element(By.ID, "lname")
    last_name.send_keys("LastName")
 
    random_email = str(random.randint(0,99999)) 
    newemail_="bisma.test+"+random_email+"@gmail.com"
 
    email = driver.find_element(By.ID, "email2")
    email.send_keys(newemail_)

 
    password = driver.find_element(By.ID, "new_password")
    password.send_keys("Auto123@")
 
    password_confirm = driver.find_element(By.ID, "password_confirmation")
    password_confirm.send_keys("Auto123@")
 
 
    terms = driver.find_element(By.XPATH, "//input[@id='check' and  @class='form-check-input']")
    terms.click()
 
    login_button = driver.find_element(By.ID,"sign-up-btn")
    login_button.click()
 
    #asserting that the browser title is correct
    title= driver.title
    print(title)
    assert driver.get== "Your user registration with Estate Agent Power has been completed successfully. The email address "
 



loginStatus = loginTest("bisma.noorein+mar07@digitsc.in", "Test123@")
if loginStatus:
    print("Login Successful")
    test_addProperty()
    #test_edit_drafted_property()
    
else:
    print("Login Failed")
    test_sign_up()


time.sleep(10)



driver.quit()