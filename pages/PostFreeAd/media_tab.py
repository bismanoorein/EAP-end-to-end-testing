import os
from pages.basepage import BasePage
import time
from pages.PostFreeAd.locators import AddPropertyLocators
from utilities.util import upload_files


class Media(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AddPropertyLocators()

        
    def media_tab(self):       
        self.click(self.locators.image_drag_drop_zone)          
        img_path1 =os.path.abspath(r'C:\\Users\\dell\\VSCode\\property.jpg') # image to be uploaded
        upload_files(img_path1)
        
               
    def assert_image(self):
        self.try_action(self.locators.uploaded_images_check,"wait_for_elements")         
          
        
   
    
             
        