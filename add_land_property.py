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
chrome_opt = webdriver.ChromeOptions()


prefs = {"credentials_enable_service": False,
     "profile.password_manager_enabled": False,"autofill.address_enabled": False}
chrome_opt.add_experimental_option("prefs", prefs)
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
    time.sleep(3)
    autoit.control_click(handle, "Button1")
    time.sleep(10)
   
    # check if it's media tab or document tab
    try:
        id=driver.find_element(By.XPATH,"//button[@type='button' and @id='add_file']")
        id.click()
        driver.find_element(By.XPATH,"//button[@type='button' and @id='add_file']").click()
    except NoSuchElementException :
       driver.find_element(By.XPATH,"//button[@type='button' and @id='add_documents']").click()
    
    time.sleep(5)
    

def test_add_land_Property():
   
    #driver.execute_script("window.location.href = 'http://127.0.0.1:8000/property-add/bG9jYXRpb24tdGFi'")
    driver.execute_script("window.location.href = 'https://test.estateagentpower.com/property-add/bG9jYXRpb24tdGFi'")

    time.sleep(5)

    # Proprty Title by selecting different name of city
    property_title=driver.execute_script("var items = [\'London\', \'Birmingham\',\'Westminster\', \'Nottingham\',\'Liverpool\',\'Manchester\'];   return items[Math.floor(Math.random()*items.length)];  ")
    
    
     #************************************************ Location tab*******************************************************************
    
    prop_type=driver.find_element(By.ID,"listing-type-land")       # Select property type 
    prop_type.click()
    element=driver.find_element(By.XPATH,"//input[@type='text' and @aria-label='Text input with segmented dropdown button'][1]")
    element.send_keys(property_title) 
    time.sleep(5)
    
    html_list = driver.find_elements(By.CLASS_NAME,"suggestion-item") 
    
    time.sleep(2)

    random_num = random.choice(html_list)    #slect random address
    
    driver.execute_script("arguments[0].click();", random_num)
    time.sleep(5) 
    
    city_list=Select(driver.find_element(By.NAME,"lstCity")) 
    print(city_list.all_selected_options) #select city from dropdown 
    city_list.select_by_value(property_title)
    time.sleep(4)
    
    driver.execute_script("getDynamicSection('description-tab','')")       #navigating to description price tab
    time.sleep(5) 

    #***************************************** Description and Price Tab***************************************************************
    
    time.sleep(5)
    driver.execute_script('$("#txtTitle").trigger("click")')
    driver.find_element(By.CSS_SELECTOR, "#txtTitle").send_keys( " Land in "+ property_title)   # Property Title

    time.sleep(2)

    driver.find_element(By.ID, "my-summernote3").click()   # Property Description
    driver.find_element(By.ID,"my-summernote3").send_keys("This description will form your property’s opening lines. Please keep the title crisp and attractive. In the description box, tell us about your property and its detailed features.This description will form your property’s opening lines. Please keep the title crisp and attractive. In the description box, tell us about your property and its detailed features.")
              
    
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
      
       
    #************************************************ Listing tab*******************************************************************

    
    
    driver.find_element(By.ID, "txtLotSize").send_keys("1000")     # Carpet house area 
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

    #************************************************ Media tab*******************************************************************
    time.sleep(3)

    driver.execute_script('$("#upload_imagebtn").trigger("click")')

    time.sleep(2)
        
    action = ActionChains(driver)
    dropzonne= driver.find_element(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")
    action.click(dropzonne).perform()   # open dialog box and upload image   
    
    
    #img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\image1.jpg') # image to be uploaded 
    img_path1 =os.path.abspath(r'D:\\eap-tests\\Images\\Land.jpg')
    upload_files(img_path1)

   
    try:
        check_image= driver.find_elements(By.XPATH,"//span[@class='listitemClass']")
        if check_image:
            print("Image uploaded successfully")
            time.sleep(5)
            driver.execute_script('$(".btn-cus-pad").trigger("click")') # Click close on popup
    except NoSuchElementException:
         print("Image not uploaded successfully")   

    time.sleep(4)    

    driver.execute_script("getDynamicSection('docs-tab','')")
    time.sleep(7)
     
    #************************************************ Documentation tab******************************************************************* 
     
   
    driver.find_element(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='MQ==']").click()  

    time.sleep(3) 

    dropzone = driver.find_element(By.ID, 'myuploadDocuments')
    driver.execute_script("arguments[0].click();", dropzone)
            
     
    time.sleep(3)

    prop_doc= os.path.abspath(r'D:\\eap-tests\\Images\\land.png') # file to be uploaded
    upload_files(prop_doc)   # upload Property registry doc

    time.sleep(3)

    driver.execute_script('$(".btn-cus-pad").trigger("click")') # Click close on popup

    time.sleep(5)   
         
   
    driver.execute_script("getDynamicSection('package-tab','')")   # navigate to EAP package page

    #************************************************ EAP Package tab*******************************************************************
    
    time.sleep(2)
    
    driver.find_element(By.XPATH,"//input[@id='percent_sign']").send_keys("5")
    driver.find_element(By.XPATH,"//span[@class='label-text']").click()
    driver.execute_script("getDynamicSection('preview-tab','')")
    
    time.sleep(10)

    agreement=driver.find_element(By.XPATH,"//a[@class='btn btn-warning btn-rounded m-2 float-end']")
     #action.click(agreement).perform()
    driver.execute_script("arguments[0].click();", agreement)
    driver.find_element(By.XPATH,"//button[@type='submit']")





loginStatus = loginTest("bisma.test@gmail.com", "Test123@")
if loginStatus:
    print("Login Successful")
    test_add_land_Property()
    #test_edit_drafted_property()
    
else:
    print("Login Failed")
  

driver.quit()