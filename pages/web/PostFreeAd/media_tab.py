import os
from pages.basepage import BasePage
import time
from pages.web.PostFreeAd.locators import AddPropertyLocators
from utilities.util import upload_files
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException


class Media(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()
        self.wait = WebDriverWait(self.browser, 10)

    def is_loaded(self):
        try:
            """Verify Media Tab is loaded."""
            self.wait_for_element(self.locators.success_message_media)
            return self.wait_for_element(self.locators.success_message_media)
        except NoSuchElementException:
            time.sleep(2)
            return self.wait_for_element(self.locators.success_message_description)

    def Upload_media(self):
        """Fill in the self details."""    
        self.wait_for_element(self.locators.image_drag_drop_zone)   
        time.sleep(2)   
        self.Upload_property_image()
        self.assert_image()
        time.sleep(2)

    def Upload_media_valuation(self):
        """Fill in the self details."""   
        self.click(self.locators.valuation_media_upload)    
        self.Upload_property_image()
        self.assert_image()        
        time.sleep(2)    

    def scroll_to_dropzone(self):
        self.browser.execute_script("window.scrollTo(0, document.body.scrollHeight/3);")

    def Upload_property_image(self):       
        self.click(self.locators.image_drag_drop_zone)          
        img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\eap-tests\\Docs\\property.jpg') # image to be uploaded
        upload_files(img_path1) 

    def add_virtual_tour(self):
        self.type(self.locators.virtual_tour_input, "https://my.matterport.com/show/?m=tWPbKvm9DVH")          
               
    def assert_image(self):
        self.try_action(self.locators.uploaded_images_check,"wait_for_elements")         
          
        
   
    
             
        