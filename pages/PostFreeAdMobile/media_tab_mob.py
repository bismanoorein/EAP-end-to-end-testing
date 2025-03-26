import os
from pages.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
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
        time.sleep(2)

    def Upload_media_valuation(self):
        """Fill in the self details."""   
        self.click(self.locators.valuation_media_upload)    
        self.Upload_property_image()
        self.assert_image()
        time.sleep(2)    
        
    def Upload_property_image(self):       
        self.click(self.locators.image_drag_drop_zone)          
        img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\property.jpg') # image to be uploaded
        upload_files(img_path1)
        
               
    def assert_image(self):
        self.try_action(self.locators.uploaded_images_check,"wait_for_elements")         
          
        
   
    
             
        