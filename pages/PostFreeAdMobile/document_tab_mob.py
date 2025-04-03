import os
import time
from pages.PostFreeAd.locators import AddPropertyLocators
from pages.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
from pages.basepage import BasePage
from utilities.util import upload_files
from selenium.webdriver.support.ui import WebDriverWait

class Documents(BasePage):
        def __init__(self, driver):
            super().__init__(driver)
            self.locators_mob = AddPropertyLocatorsMob()
            self.wait=WebDriverWait(self.browser, 10)

        def is_loaded(self):
            """Verify Document Tab is loaded."""
            return self.wait_for_element(self.locators_mob.success_message_docs)
        
        def upload_required_documents(self):
            self.docs_tab_land() 
            self.assert_doc()          
            self.docs_tab_env()
            self.assert_doc()
            self.docs_tab_drainage()
            self.assert_doc()
            time.sleep(2)
            

        def docs_tab_land(self):
             # upload land regitry doc
            path_landrgstry= os.path.abspath(r'D:\\eap-tests\\Images\\land.png') # file to be uploaded
            land_registry=self.wait_for_element(self.locators_mob.upload_land_registry)   
            land_registry.send_keys(path_landrgstry)           
            time.sleep(2)
        
        #upload envirnoment doc
        def docs_tab_env(self):   
            path_env= os.path.abspath(r'D:\\eap-tests\\Images\\land.png') # file to be uploaded
            env=self.wait_for_element(self.locators_mob.upload_env)   
            env.send_keys(path_env)           
            time.sleep(2)
            
        def docs_tab_drainage(self): 
            path_drainage= os.path.abspath(r'D:\\eap-tests\\Images\\land.png') # file to be uploaded
            drainage=self.wait_for_element(self.locators_mob.upload_drainage)   
            drainage.send_keys(path_drainage)           
            time.sleep(2)

        def assert_doc(self):
            self.try_action(self.locators_mob.if_image_uploaded,print("Land document uploaded successfully"))             
            # # Check for the 'Environment report' file
            # self.try_action(self.locators_mob.env_doc_check,print("Environment document uploaded successfully"))
            # self.try_action(self.locators_mob.local_doc_check,print("Local document uploaded successfully"))
                    