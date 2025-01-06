import datetime
import os
import random
import time
import autoit
from selenium.webdriver.support.ui import Select
from typing import Self
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
from utilities.util import  create_dob,generate_random_phone_number, upload_files
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementNotInteractableException
from selenium.webdriver.common.keys import Keys



class AddPropertyPage:
    def __init__(self, driver):
        self.browser = driver
        #self.url = "https://test.estateagentpower.com/property-add/bG9jYXRpb24tdGFi?mode=add"
        #self.url = "http://estateagentpower.test/property-add/bG9jYXRpb24tdGFi?mode=add"
    
    

        # Locators of location tab
        self.property_type = (By.ID, "listing-type-residential")
        self.save_and_next_button=(By.XPATH,"//button[@class='btn-warning  btn btn-rounded' and @id='saveProperty']")
        self.id_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='identity_proof']")
        self.address_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='address_proof']")           
        self.cookies=(By.XPATH,"//div/button[@id='cookie-consent-accept']")
        self.map=(By.XPATH,"//*[@id='map']/div/div[3]/div[1]/div[1]")
        self.hidden_lat=(By.XPATH,"//*[@name='txtLatitude' and @id='lat']")
        self.hidden_long=(By.NAME,"txtLongitude")
        
        # Locators of description tab
        self.title=(By.XPATH,"//input[@name='txtTitle' and @id='txtTitle']")
        #self.description=(By.XPATH, "//div[@class='note-editable']")
        self.description=(By.XPATH,"//div//*[@id='txtDescription' and @placeholder='Description']")
        self.prop_status=(By.XPATH, "//div//select[@id='hotoffer_text' or @id='property_status']")
        self.prop_ownership=(By.XPATH,"//div[@id='slidingDiv']//input[@id='free_hold']")
        self.shared=(By.ID,"no_shared")
        self.asking_price=(By.XPATH, "//input[@id='txtPrice']")
        self.minimum_price=(By.ID, "txtMinimumOfferPrice")
        self.exclusive_prop=(By.XPATH,"//div[@id='pltfrms_listed_div']//input[@id='pltfrms_listed_no']")
        self.accpet_offer_greaterthan_minimum_price=(By.ID,"auto_accept_offer")
        self.accept_offer_less_than_min_price=(By.ID,"yes_min_offer")

        # Locators of listing tab
        self.structure_type=(By.XPATH, "//div//select[@id='lstStructureType']")
        self.carpet_area=(By.ID, "txtSizeNumber")
        self.completed_yr =(By.ID, "lstYear")
        self.bedroom= (By.ID, "txtBedrooms")
        self.bathroom=(By.ID, "txtBathrooms")
        self.availability=(By.XPATH, "//div//input[@name='txtAvailableDate'  and @placeholder='dd-mm-yyyy']")
        self.availability1=(By.XPATH, "//div[@class='input-group']//input[@name='txtAvailableDate']")  
        self.date_css=(By.CSS_SELECTOR, ".date-input")  
        self.availability2=(By.XPATH,"//div//input[@class='form-control form-control-2 w-100 allowFutureDate date-input input active']")
        self.external_info=(By.ID,"txtExternalConstruction")        
        self.close_slot=(By.CSS_SELECTOR,"#slotsModal .btn-close")

        # Locators of Media tab
        self.image_drag_drop_zone=(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")
       
       
        # Locators of Amenities tab  
        self.amenities_list= (By.ID, "amenities_list") 
        self.submit_button_valuation=(By.XPATH,"//div//button[@id='amenities_submit']")
        self.swal_msg=(By.XPATH,"//div[@class='swal-modal']//div[@class='swal-text']") 
        self.okay=(By.XPATH,"//div//button[@class='swal-button swal-button--confirm']")   

        # Locators of yield tab
        self.yield_box=(By.XPATH,"//input[@class='yield']")
        self.yield_value_field=(By.XPATH,"//input[@id='yield_value']")

        # Locators on docs tab
        self.upload_land_registry=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='MQ==']")
        self.doc_zone=(By.ID, 'myuploadDocuments')
        self.upload_env=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='Mw==']")
        self.upload_local=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='NQ==']")

        # Locators on EAP Package tab
        self.percentage=(By.XPATH,"//input[@id='percent_sign']")
        self.consent_checkbox=(By.XPATH,"//span[@class='label-text']")

        # Locators on preview page
        self.alert_msg=(By.XPATH,"//div[@class='col-12']//p[@class='alert alert-warning']")
        self.terms_condn=(By.XPATH,"//div//input[@id='accept_terms']")
        self.sign_agrmnt=(By.XPATH,"//div//button[@id='btn-sign-agreement']")

        # Locators on My Properties Page
        self.view=(By.XPATH,"//div//a[@class='btn btn-primary btn-rounded btn-sm'][1]")

        # lOcators of Valuation
        self.valuation=(By.XPATH,"//div[@class='col-md-12']//button[@data-bs-target='#propertyEvaluation']")
        self.ok_button=(By.XPATH,"")

    
    def navigate_to_post_free_add_form(self):
        base_url=self.browser.current_url
        add_prop_url=base_url+'property-add/bG9jYXRpb24tdGFi'
        self.browser.get(add_prop_url)

         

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

    def select_prop_type(self,type):
        select_prop = WebDriverWait(self.browser, 10).until(EC.presence_of_all_elements_located((By.XPATH, "//div[@class='card shadow listing-type-card']")))
        select_type = Select(select_prop)
        self.browser.execute_script('arguments[0].click()', select_type.deselect_by_visible_text(type))
        # self.browser.find_element(*self.property_type).click()     
    def accept_cookies(self):
         self.browser.find_element(*self.cookies).click()

    def name_title_of_property(self):
        
        property_title=self.browser.execute_script("var items = [\'Magnificent Art Deco Style Family Home On Quiet Street\', \'Cheapest House On A Private Street\',\'A Grand Resort-Style Entertainer\', \'Family Perfection In A Dress Circle Setting\',\'Large Family Home In A Great Location\',\'Stylish Entertainer Close To Local Attractions\'];   return items[Math.floor(Math.random()*items.length)];  ")
        prop_title=WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.title))  
        time.sleep(3)       
        prop_title.click()
        #self.browser.find_element(*self.title).click()
        time.sleep(2)
        self.browser.find_element(*self.title).send_keys(property_title)        
        prop_title.send_keys(property_title)
        
   
    def navigate_to_description(self):
        #self.browser.find_element(*self.save_and_next_button).click() 
        self.browser.execute_script("getDynamicSection('description-tab','')")     # navigating to description tab 
                
    def navigate_to_listing(self):
        try:
          self.browser.execute_script("document.getElementById('saveProperty').click(); ")   
        except Exception as e:
          print(e)
          self.browser.execute_script("getDynamicSection('listing-tab','tab')")      # navigating to listing tab             
   
    def navigate_to_media(self):
        self.browser.execute_script("getDynamicSection('media-tab','')")        # navigating to media tab  

    def navigate_to_amenities(self):
        self.browser.execute_script("getDynamicSection('amenities-tab','')")        # navigating to media tab     

    def add_description_tab_details(self):
        try:
            agent_box=self.browser.find_element(By.XPATH,"//input[@id='chk_sell_behalf_of_vendor' and @name='chk_sell_behalf_of_vendor']")
            if agent_box:
              self.browser.execute_script('arguments[0].click()', agent_box)
        except NoSuchElementException:
            print("This user is not an agent") 
        
        self.browser.find_element(*self.description).click()
        time.sleep(2)
        # self.browser.find_element(*self.description).send_keys("This 1,523 square foot single-family home has 3 bedrooms and 3.0 bathrooms. It is located at 3991 Bleacher Ave, Burbank, California.” Way too short. Only includes basic information.  The property description is repetitive, as it contains data already available to a reader in the property information area.")
        #time.sleep(2)
        self.browser.find_element(*self.description).send_keys("This 1,523 square foot single-family home has 3 bedrooms and 3.0 bathrooms. It is located at 3991 Bleacher Ave, Burbank, California.” Way too short. Only includes basic information.  The property description is repetitive, as it contains data already available to a reader in the property information area.")
        time.sleep(2)
        select_status=self.browser.find_element(*self.prop_status)
        status_dropdown= Select(select_status)
        status_dropdown.select_by_visible_text("New")             
        time.sleep(2)
        self.browser.execute_script('$("#free_hold").trigger("click")')
        self.browser.execute_script('$("#no_shared").trigger("click")')

        # Wait for asking price element to be present and send keys
        asking_price_input = WebDriverWait(self.browser, 10).until(
        EC.presence_of_element_located(self.asking_price)
         ) 
        asking_price_input.send_keys("5000000")

    # Wait for minimum price element to be present and send keys
        minimum_price_input = WebDriverWait(self.browser, 10).until(
        EC.presence_of_element_located(self.minimum_price)
         )
        minimum_price_input.send_keys("4000000")

     # Wait for pltfrms_listed_no element to be clickable and trigger click event
        pltfrms_listed_no_button = WebDriverWait(self.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "pltfrms_listed_no"))
        )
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
       
    def listing_tab(self): 
         # Add WebDriverWait with expected conditions
        select_structure_type = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.structure_type))
        time.sleep(3)
        structure_dropdown = Select(select_structure_type)        
        structure_dropdown.select_by_value('1')

         # Wait for carpet area element to be clickable and send keys
        carpet_area_element = WebDriverWait(self.browser, 10).until(EC.element_to_be_clickable(self.carpet_area))
        carpet_area_element.click()
        carpet_area_element.send_keys("1000")

        # Select construction year
        select_construction_year = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.completed_yr))
        year_dropdown = Select(select_construction_year)
        year_dropdown.select_by_value('2020')

        # Select bedrooms
        select_bedrooms = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.bedroom))
        bedroom_dropdown = Select(select_bedrooms)
        bedroom_dropdown.select_by_value('5')

        # Select bathrooms
        select_bathroom = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.bathroom))
        bathroom_dropdown = Select(select_bathroom)
        bathroom_dropdown.select_by_value('5')
 
       # Select Availability handover date
        
        #date = availability_date()
        date=datetime.datetime.now()
        #current_date = datetime.now()
        current_day = date.today
        current_month = date.strftime('%b')  # 'Jan', 'Feb', etc.
        format_date= datetime.date.strftime(date,"%d-%m-%Y") 
        try:
           input_date=WebDriverWait(self.browser, 10).until(EC.presence_of_element_located(self.availability1))  
           print(input_date)            
           if input_date:                              
                self.browser.execute_script("$('.date-input').val(arguments[0]);",format_date)
                external_field=WebDriverWait(self.browser,10).until(EC.visibility_of_element_located(self.external_info))
                external_field.send_keys("Extra information")
            
            # Wait for property visit modal button to be clickable and trigger click event
                visit_modal_button = WebDriverWait(self.browser, 10).until(EC.element_to_be_clickable((By.ID, "btn-property-visit-modal")))
                self.browser.execute_script('arguments[0].click()', visit_modal_button)

            # Wait for input fields for start time and end time to be present and set values
                start_time_input = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[name^='start_time']"))
                )
                self.browser.execute_script('arguments[0].value = "11:00"', start_time_input)

                end_time_input = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[name^=\'end_time\']"))
                )
                self.browser.execute_script('arguments[0].value = "15:00"', end_time_input)     
                
                #self.browser.find_element(By.XPATH,"//div[@class='copy-days']//input[@value='SUNDAY']").click()    # mark checkbox sunday for same slot availablity
                self.browser.execute_script('$("#btn-save-slots").trigger("click")')  # save slots
            
                self.browser.execute_script('$(".swal-button--confirm").trigger("click")') # Click ok on popup
                time.sleep(2)
                self.browser.execute_script('$(".swal-button--confirm").trigger("click")')
                #self.browser.find_element(self.close_slot).click()  # close property visit model       
        except Exception as e:
                print(f"Error: {e}")
                blocking_elements = self.browser.find_elements(By.XPATH, "//*")
                for element in blocking_elements:
                    if element.is_displayed():
                        print(element.get_attribute("outerHTML"))
        except TimeoutException:
                print("This form is for valuation")
        
                     
    def check_media_or_doc(self):
        try:
          id=self.browser.find_element(By.XPATH,"//button[@type='button' and @id='add_file']")    # check if it's media tab or document tab
          id.click()    
          time.sleep(10)   
          #self.browser.find_element(By.XPATH,"//button[@type='button' and @id='add_file']").click()    
        except NoSuchElementException :
          self.browser.find_element(By.XPATH,"//button[@type='button' and @id='add_documents']").click()
          time.sleep(5)
    
    def media_tab(self):
        #self.browser.get()
        #action = ActionChains(self)
        #dropzone= WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")))
        dropzone=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.image_drag_drop_zone))
        #action.click(dropzone).perform()(self.browser, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name^=\'end_time\']'))
        dropzone.click()
    
        img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\property.jpg') # image to be uploaded
        upload_files(img_path1)
        
               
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

    def amenities_tab(self):    
        checkboxes =WebDriverWait(self.browser,10).until(EC.presence_of_all_elements_located(self.amenities_list))
        time.sleep(3)
        random_checkbox = random.choice(checkboxes)
        self.browser.execute_script("arguments[0].checked = true;", random_checkbox)
        
    def navigate_to_yield(self):
        self.browser.execute_script("getDynamicSection('yield-tab','')")
       
    def yield_tab(self):   
        checkbox_yield_yes=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.yield_box))
        checkbox_yield_yes.click()
        time.sleep(2)
        yield_val=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.yield_value_field))
        yield_val.send_keys("5")
    
    def navigate_to_docs(self):
        self.browser.execute_script("getDynamicSection('docs-tab','')")

    def docs_tab_land(self):
            # upload land regitry doc
        land=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.upload_land_registry))
        land.click()
        time.sleep(3) 
        dropzone = WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.doc_zone))
        dropzone.click()
        #self.browser.execute_script("arguments[0].click();", dropzone)             
        time.sleep(3)
        path_landrgstry= os.path.abspath(r'D:\\eap-tests\\Images\\land.png') # file to be uploaded
        upload_files(path_landrgstry)
        time.sleep(3)
        
        #upload envirnoment doc
    def docs_tab_env(self):    
        env=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.upload_env))
        env.click()
        time.sleep(3)
        dropzone = WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.doc_zone))
        dropzone.click()
        #self.browser.execute_script("arguments[0].click();", dropzone)        
        time.sleep(5)
        path_env= os.path.abspath(r'D:\\eap-tests\\Images\\env.png') # file to be uploaded
        upload_files(path_env)        
        time.sleep(3)
            
    def docs_tab_local(self): 
        local=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.upload_local))
        local.click()
        time.sleep(3)
        dropzone = WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.doc_zone))
        dropzone.click()
        #self.browser.execute_script("arguments[0].click();", dropzone)
        time.sleep(5)        
        path_local= os.path.abspath(r'D:\\eap-tests\\Images\\local.JPG') # file to be uploaded
        upload_files(path_local)    # upload local authority
        time.sleep(3)

                
    def navigate_to_package(self):    
        self.browser.execute_script("getDynamicSection('package-tab','')")   # navigate to EAP package page
        time.sleep(2)

        #************************************************ EAP Package tab*******************************************************************
    def package_tab(self): 
        #enter_comm=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.percentage))
        #enter_comm.clear()
        #enter_comm.send_keys("5")
        check_box=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.consent_checkbox))
        check_box.click()
        #self.browser.find_element(By.XPATH,"//input[@id='percent_sign']").send_keys("5")
        #self.browser.find_element(By.XPATH,"//span[@class='label-text']").click()
        
    def navigate_to_preview(self):
        self.browser.execute_script("getDynamicSection('preview-tab','')")

    def assert_preview_page(self):
        alert=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.alert_msg))
        assert alert.is_displayed
        print(alert.text)

    def navigate_to_valuation_form(self):
        base_url=self.browser.current_url
        valuation_page_url=base_url+ 'property-add/valuation/bG9jYXRpb24tdGFi'
        #valuation_page_url=base_url+'valuation-intro'
        self.browser.get(valuation_page_url)

    def valuation_description(self):
        try:
            description=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.description))
            description.click()
            description.send_keys("An exquisite penthouse offering panoramic views of the city skyline. This contemporary residence is perfect for urban professionals or families looking for modern living in the heart of the city.An exquisite penthouse offering panoramic views of the city skyline. This contemporary residence is perfect for urban professionals or families looking for modern living in the heart of the city.")
            time.sleep(2)
            # self.browser.find_element(*self.description).send_keys("This 1,523 square foot single-family home has 3 bedrooms and 3.0 bathrooms. It is located at 3991 Bleacher Ave, Burbank, California.” Way too short. Only includes basic information.  The property description is repetitive, as it contains data already available to a reader in the property information area.")
            #time.sleep(2)
            #self.browser.find_element(*self.description).send_keys("An exquisite penthouse offering panoramic views of the city skyline. This contemporary residence is perfect for urban professionals or families looking for modern living in the heart of the city.An exquisite penthouse offering panoramic views of the city skyline. This contemporary residence is perfect for urban professionals or families looking for modern living in the heart of the city.")
           
            time.sleep(2)
            select_status=self.browser.find_element(*self.prop_status)
            status_dropdown= Select(select_status)
            status_dropdown.select_by_visible_text("New")             
            time.sleep(2)
            self.browser.execute_script('$("#free_hold").trigger("click")')
            time.sleep(2)
            self.browser.execute_script('$("#no_shared").trigger("click")')
        except NoSuchElementException:
            print("No element found")        

    def free_property_valuation(self):
        open_free_valuation=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.valuation))
        open_free_valuation.click()
        time.sleep(3)
        name=self.browser.find_element(By.XPATH,"//div//input[@id='username' and @name='username']")
        name.click()
        name.send_keys("Automated Valuation")
        time.sleep(2)
        email=self.browser.find_element(By.XPATH,"//div//input[@id='EmailId' and @name='email']")
        email.click()
        email.send_keys("sellertest29+automated_valuation@gmail.com")        
        time.sleep(2)
        submit=self.browser.find_element(By.XPATH,"//div//button[@id='submit_val']")
        submit.click()
        time.sleep(2)
       
        

    def media_tab_valuation(self):
        self.browser.find_element(By.XPATH,"//div//button[@name='property_images']").click()
        
        #dropzone= WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")))
        dropzone=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.image_drag_drop_zone))        
        self.browser.execute_script('arguments[0].click()', dropzone)
   
        img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\property.jpg') # image to be uploaded
        upload_files(img_path1)
        time.sleep(5)
        self.browser.find_element(By.XPATH,"//*[@id='exampleModalCenter']//div//button[@class='btn-close']").click()
        
    def submit_valuation(self):
        submit=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.submit_button_valuation))
        self.browser.execute_script('arguments[0].click()', submit)
        ok=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.ok_button))
        self.browser.execute_script('arguments[0].click()', ok)
        time.sleep(2)

    def assert_valuation_form(self):        
        swal=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.swal_msg))  
        assert swal.is_displayed
        print(swal.text)  
        button_ok=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.okay))  
        button_ok.click()
        time.sleep(2)

    def  action_on_preview(self):
        accept_terms=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.terms_condn))
        self.browser.execute_script('arguments[0].click()',accept_terms)
        time.sleep(1)
        sign_agrmnt_btn=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.sign_agrmnt))
        self.browser.execute_script('arguments[0].click()',sign_agrmnt_btn)
        time.sleep(3)
        self.browser.switch_to.window
        # Get the handles of both tabs
        tabs = self.browser.window_handles

        # Switch to the second tab
        self.browser.switch_to.window(tabs[1])

        # Perform actions in the second tab
        print("Switched to second tab:", self.browser.title)

    def my_prop_view_button(self):
        view_button=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.view))
        view_button.click()

        