
import datetime
import os
import random
import time
import autoit
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.common.exceptions import NoSuchElementException
from utilities.util import availability_date, create_dob,generate_random_phone_number, upload_files
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementNotInteractableException
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.common.exceptions import TimeoutException
from selenium import webdriver


class AddPropertyJsonPage:
    def __init__(self, driver):
        self.browser = driver
        #self.url = "https://test.estateagentpower.com/property-add/bG9jYXRpb24tdGFi?mode=add"
        self.url = "https://staging.estateagentpower.com/property-add/bG9jYXRpb24tdGFi?mode=add"
        #self.url = "http://estateagentpower.test/property-add/bG9jYXRpb24tdGFi?mode=add"
    
    

        # Locators of location tab
        self.property_type = (By.ID, "listing-type-residential")
        self.save_and_next_button=(By.XPATH,"//button[@class='btn-warning  btn btn-rounded' and @id='saveProperty']")
        self.id_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='identity_proof']")
        self.address_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='address_proof']")           
        self.cookies=(By.XPATH,"//div[@id='cookie-consent-popup']//div/button[@id='cookie-consent-accept']")
        self.map=(By.XPATH,"//*[@id='map']/div/div[3]/div[1]/div[1]")
        self.hidden_lat=(By.XPATH,"//*[@name='txtLatitude' and @id='lat']")
        self.hidden_long=(By.NAME,"txtLongitude")
        
        # Locators of description tab
        self.title=(By.XPATH,"//input[@name='txtTitle' and @id='txtTitle']")
        #self.description=(By.XPATH, "//div[@class='note-editable']")
        self.agent_box=(By.XPATH,"//div//input[@name='chk_sell_behalf_of_vendor' and @id='chk_sell_behalf_of_vendor']")
        self.description=(By.XPATH,"//div[@class='mytooltip w-100']//*[@id='txtDescription' and @placeholder='Description']")
        self.prop_status=(By.ID, "hotoffer_text")
        self.prop_ownership=(By.XPATH,"//div[@id='slidingDiv']//input[@id='free_hold']")
        self.shared=(By.ID,"no_shared")
        self.asking_price=(By.XPATH, "//input[@id='txtPrice']")
        self.minimum_price=(By.ID, "txtMinimumOfferPrice")
        self.exclusive_prop=(By.XPATH,"//div[@id='pltfrms_listed_div']//input[@id='pltfrms_listed_no']")
        self.accpet_offer_greaterthan_minimum_price=(By.ID,"auto_accept_offer")
        self.accept_offer_less_than_min_price=(By.ID,"yes_min_offer")

        # Locators of listing tab
        self.structure_type=(By.ID, "lstStructureType")
        self.carpet_area=(By.ID, "txtSizeNumber")
        self.completed_yr =(By.ID, "lstYear")
        self.bedroom= (By.ID, "txtBedrooms")
        self.bathroom=(By.ID, "txtBathrooms")
        self.availability=(By.XPATH, "//input[@name='txtAvailableDate' ]")  
        self.external_info=(By.ID,"txtExternalConstruction")        
        self.close_slot=(By.CSS_SELECTOR,"#slotsModal .btn-close")

        # Locators of Media tab
        self.image_drag_drop_zone=(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")
       
       
        # Locators of Amenities tab  
        self.amenities_list= (By.ID, "amenities_list")
        self.custom_amenities=(By.XPATH,"//div//a[@class='btn btn-link add-more-amenities' and @data-id='1']") 
        self.input_field_amenity=(By.XPATH,"//div[@class='input-group mb-3']//input[@id='data_amenities']")
        self.add_amenity_button=(By.XPATH,"//div[@class='input-group mb-3']//button[@id='add_amenities']")

        # Locators of yield tab
        self.yield_box=(By.XPATH,"//div//input[@class='yield']")
        self.yield_value_field=(By.XPATH,"//input[@id='yield_value']")

        # Locators on docs tab
        self.upload_land_registry=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='MQ==']")
        self.doc_zone=(By.ID, 'myuploadDocuments')
        self.upload_env=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='Mw==']")
        self.upload_local=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='NQ==']")

        # Locators on EAP Package tab
        self.percentage=(By.XPATH,"//input[@id='percent_sign']")
        self.consent_checkbox=(By.XPATH,"//input[@class='pltfrms_consent' and @id='pltfrms_consent']")

        # Locators on preview page
        self.alert_msg_to_submit_property=(By.XPATH,"//div[@class='col-12']//p[@class='alert alert-warning']")
        self.alert_msg_to_complete_profile=(By.XPATH,"")
        self.accept_term_chk=(By.XPATH,"//div/input[@id='accept_terms']")
        self.submit=(By.CSS_SELECTOR,".btn btn-warning btn-rounded m-2 sticky-button-submit")
        self.submit_button=(By.XPATH,"//div//button[@id='submit-property-button']")
        self.submit_popup=(By.XPATH,"//p[contains(text(), 'submitted')]")

    def open(self):
        self.browser.get(self.url)

      
   
      

    def setlocation(self, latitude, longitude):                 
              # Wait for latitude elements
               lat_elements = WebDriverWait(self.browser, 10).until(
               EC.presence_of_all_elements_located((By.NAME, "txtLatitude"))
          )

        # Use the first element if available
               self.hidden_lat = lat_elements[0] if lat_elements else None

        # Wait for longitude elements
               long_elements = WebDriverWait(self.browser, 10).until(
            EC.presence_of_all_elements_located((By.NAME, "txtLongitude"))
        )

        # Use the first element if available
               self.hidden_long = long_elements[0] if long_elements else None
 
        # Set values if elements are found
               if self.hidden_lat is not None and self.hidden_long is not None:
                self.browser.execute_script("arguments[0].value = arguments[1];", self.hidden_lat, latitude)
                self.browser.execute_script("arguments[0].value = arguments[1];", self.hidden_long, longitude)
        
        
    
   
    def input_details(self):       
        #self.browser.find_element(*self.lname).send_keys(lname)      
        ph_no= generate_random_phone_number()
        phno=self.browser.find_element(*self.phone_number)
        phno.click()
        phno.clear()
        phno.send_keys(ph_no)
        date_of_birth=create_dob()
        dob=self.browser.find_element(*self.dob)
        dob.clear()
        dob.send_keys(date_of_birth)
                            
    def upload_files(self,idproof,addressproof):
         self.browser.find_element(*self.id_proof).send_keys(idproof)
         self.browser.find_element(*self.address_proof).send_keys(addressproof)

    def prop_type(self):
        select_prop = WebDriverWait(self.browser, 10).until(EC.element_to_be_clickable((By.ID, "listing-type-residential")))
        self.browser.execute_script('arguments[0].click()', select_prop)
        # self.browser.find_element(*self.property_type).click()
         
    def accept_cookies(self):
         self.browser.find_element(*self.cookies).click()

    def name_title_of_property(self,property_details):      
        prop_title=WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.title))  
        time.sleep(3)       
        prop_title.click()
        
        time.sleep(2)
        # Select a random title from the titles array
        random_title = random.choice(property_details['titles'])
        #self.browser.find_element(*self.title).send_keys(property_details['title'])        
        #prop_title.send_keys(property_details['title'])
        prop_title.send_keys(random_title)
        
   
    def save_and_next(self):
        #self.browser.find_element(*self.save_and_next_button).click() 
        self.browser.execute_script("getDynamicSection('description-tab','')")     # navigating to description tab 
                
    def navigate_to_listing(self):
        self.browser.execute_script("getDynamicSection('listing-tab','')")        # navigating to listing tab             
   
    def navigate_to_media(self):
        self.browser.execute_script("getDynamicSection('media-tab','')")        # navigating to media tab  

    def navigate_to_amenities(self):
        self.browser.execute_script("getDynamicSection('amenities-tab','')")        # navigating to media tab   

    def accept_i_am_agent(self) :
         try:
              agent_chk_box=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.agent_box))
              self.browser.execute_script('arguments[0].click()', agent_chk_box)  
         except TimeoutError:
              print("User is not an agent")         

    def add_description_tab_details(self, Property_details):
        #agent_chk_box=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.agent_box))
        #self.browser.execute_script('arguments[0].click()', agent_chk_box)
        desc=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.description))
        desc.click()
        desc.send_keys(Property_details['description'])
        time.sleep(2)
        

        # Wait for asking price element to be present and send keys
        asking_price_input = WebDriverWait(self.browser, 10).until(
        EC.presence_of_element_located(self.asking_price) ) 
        asking_price_input.send_keys(Property_details['asking_price'])

        # Wait for minimum price element to be present and send keys
        minimum_price_input = WebDriverWait(self.browser, 10).until(
        EC.presence_of_element_located(self.minimum_price))
        minimum_price_input.send_keys(Property_details['minimum_price'])

        # Wait for pltfrms_listed_no element to be clickable and trigger click event
        pltfrms_listed_no_button = WebDriverWait(self.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "pltfrms_listed_no")))
        self.browser.execute_script('arguments[0].click()', pltfrms_listed_no_button)

    # Add a short wait if necessary
        time.sleep(1)

    # Wait for auto_accept_offer element to be clickable and trigger click event
        auto_accept_offer_button = WebDriverWait(self.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "auto_accept_offer"))
        )
        self.browser.execute_script('arguments[0].click()', auto_accept_offer_button)

    # Wait for yes_min_offer element to be clickable and trigger click event
        yes_min_offer_button = WebDriverWait(self.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "yes_min_offer"))
        )
        self.browser.execute_script('arguments[0].click()', yes_min_offer_button)
       
    def listing_tab(self,property_details): 
        try:
            # Add WebDriverWait with expected conditions
            select_structure_type = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.structure_type))
            time.sleep(3)
            structure_dropdown = Select(select_structure_type)        
            structure_dropdown.select_by_value('1')
        except TimeoutException:
            select_structure_type = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.find_element(By.XPATH,"//div//select[@class='form-select valid'  and @id='lstStructureType']"))
            )
            time.sleep(3)
            structure_dropdown = Select(select_structure_type)        
            structure_dropdown.select_by_value('2')
        # Select bedrooms
        select_bedrooms = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.bedroom))
        bedroom_dropdown = Select(select_bedrooms)
        bedroom_dropdown.select_by_value(property_details['bedroom'])

        # Select bathrooms
        select_bathroom = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.bathroom))
        bathroom_dropdown = Select(select_bathroom)
        bathroom_dropdown.select_by_value(property_details['bathroom'])
 
      
        external_field=WebDriverWait(self.browser,10).until(EC.visibility_of_element_located(self.external_info))
        external_field.send_keys("Extra information")
       
    
        
    def media_tab(self):
        #self.browser.get()
        #action = ActionChains(self)
        #dropzone= WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")))
        dropzone=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.image_drag_drop_zone))
        #action.click(dropzone).perform()(self.browser, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name^=\'end_time\']'))
        dropzone.click()
    
        img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\property.jpg') # image to be uploaded
        upload_files(img_path1)
        time.sleep(5)
        
               
    def assert_image(self):
        try:        
           #check_image= self.browser.find_elements(By.XPATH,"//span[@class='close upload-img-close']")
           #uploaded_images=self.browser.find_elements(By.XPATH,"//div/div[@id='imageListId']")
           uploaded_images = WebDriverWait(self.browser, 10).until(EC.presence_of_all_elements_located((By.XPATH, "//div/div[@id='imageListId']")) )
          
           if uploaded_images:
              print("Image uploaded successfully")                  
        except NoSuchElementException:
            print("Image not uploaded successfully")   
    def assert_doc(self):
        try:
                land_file = self.browser.find_element(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Land Registry title deeds']")
                if land_file:
                   print("Land image uploaded successfully")
        except NoSuchElementException:
                pass
        
        # Check for the 'Environment report' file
        try:
                env_file = self.browser.find_element(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Environment report']")
                if env_file:
                 print("Env image uploaded successfully")
        except NoSuchElementException:
                pass

        # Check for the 'Local Authority Search' file
        try:
                 local_file = self.browser.find_element(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Local Authority Search']")
                 if local_file:
                  print("Local image uploaded successfully")
        except NoSuchElementException:
                 pass       
        except NoSuchElementException:
            print("Image not uploaded successfully")   

    def amenities_tab(self,property_details):  
        try:
        
            addmore_text =WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.custom_amenities))
            time.sleep(3)
            addmore_text.click()
            check_amenity_popup=self.browser.find_element(By.XPATH,"//div//h5[@id='myModalLabel1']") 
            if check_amenity_popup:                 
                type_field=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.input_field_amenity))
                type_field.send_keys(property_details['amenities'])
                time.sleep(2)
                add_button=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.add_amenity_button))
                add_button.click()
        except (ElementNotInteractableException, TimeoutException):
                checkboxes =WebDriverWait(self.browser,10).until(EC.presence_of_all_elements_located(self.amenities_list))
                time.sleep(3)
                random_checkbox = random.choice(checkboxes)
                self.browser.execute_script("arguments[0].checked = true;", random_checkbox)
                time.sleep(2)
        
    def navigate_to_yield(self):
        time.sleep(2)
        self.browser.execute_script("getDynamicSection('yield-tab','')")
       
    def yield_tab(self,property_details):   
        checkbox_yield_yes=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.yield_box))
        try:
            self.browser.execute_script('arguments[0].click()',checkbox_yield_yes)
            time.sleep(2)
            yield_val=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.yield_value_field))
            yield_val.send_keys(Keys.CONTROL+ 'a')
            yield_val.send_keys(property_details['yield'])
        except ElementClickInterceptedException:
             accept_popup=self.browser.find_element(By.XPATH,"")
    def navigate_to_docs(self):
        self.browser.execute_script("getDynamicSection('docs-tab','')")

       
                
    def navigate_to_package(self):    
        self.browser.execute_script("getDynamicSection('package-tab','')")   # navigate to EAP package page
        time.sleep(2)

        #************************************************ EAP Package tab*******************************************************************
    def package_tab(self,property_details): 
        #enter_comm=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.percentage))
        #enter_comm.clear()
        #enter_comm.send_keys("5")
        check_box=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.consent_checkbox))
        self.browser.execute_script('arguments[0].click()', check_box)
        eap_comm=self.browser.find_element(By.XPATH,"//div//input[@id='percent_val' and @name='percent_val']")
        eap_comm.send_keys(Keys.CONTROL + 'a')
        eap_comm.send_keys(property_details['commission'])
        
        
    def navigate_to_preview(self):
        self.browser.execute_script("getDynamicSection('preview-tab','')")

    def assert_preview_page(self):
        try:
            alert=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.alert_msg_to_submit_property))
            assert alert.is_displayed()
            print(alert.text)
            return alert.text
        except NoSuchElementException:
             alert=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.alert_msg_to_complete_profile))
             assert alert.is_displayed()
             print("User Profile is not complete")
             return alert.text
    def submit_property(self):
         accept_terms=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.accept_term_chk))         
         self.browser.execute_script('arguments[0].click()', accept_terms) 
         submit_button=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.submit_button)) 
         self.browser.execute_script('arguments[0].click()', submit_button)
         
    def assert_submit_successfully(self):
         try:
            alert=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.submit_popup))
            assert alert.is_displayed()
         except NoSuchElementException:
              print(" Not submitted successfully")     