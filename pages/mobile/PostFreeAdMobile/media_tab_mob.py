import os
from pages.mobile.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
from pages.basepage import BasePage
import time
from utilities.util import upload_files
from selenium.webdriver.support.ui import WebDriverWait


class Media(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators_mob = AddPropertyLocatorsMob()
        self.wait = WebDriverWait(self.browser, 10)

    def is_loaded(self):
        """Verify Media Tab is loaded."""
        return self.wait_for_element(self.locators_mob.success_message_media)

    def Upload_media(self):
        """Fill in the self details."""          
        self.Upload_property_image()
        self.assert_image()
        time.sleep(3)
        self.upload_floor_plan()
        time.sleep(3)

    def Upload_media_valuation(self):
        """Fill in the self details."""   
        self.click(self.locators_mob.valuation_media_upload)    
        self.Upload_property_image()
        self.assert_image()
        time.sleep(2)    
        
    def Upload_property_image(self):   
        img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\eap-tests\\Docs\\property.jpg') # image to be uploaded"C:\Users\dell\VSCode\eap-tests\Docs\property.jpg"
        image=self.wait_for_element(self.locators_mob.image)
        image.send_keys(img_path1)

    def upload_floor_plan(self):
        img_path2 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\eap-tests\\Docs\\floorplan.jpg') # image to be uploaded
        floor_plan=self.wait_for_element(self.locators_mob.floor_plan)
        floor_plan.send_keys(img_path2)
       
        
               
    def assert_image(self):
        self.try_action(self.locators_mob.if_image_uploaded,"wait_for_elements")         
          
        
   
    
             
        