import os
import time
from pages.web.PostFreeAd.locators import AddPropertyLocators
from pages.basepage import BasePage
from utilities.util import upload_files
from selenium.webdriver.support.ui import WebDriverWait

class Documents(BasePage):
        def __init__(self, driver):
            super().__init__(driver)
            self.locators = AddPropertyLocators()
            self.wait=WebDriverWait(self.browser, 10)

        def is_loaded(self):
         """Verify Description Tab is loaded."""
         return self.wait_for_element(self.locators.success_message_docs)
        
        def upload_required_documents(self):
            self.docs_tab_land()           
            self.docs_tab_env()
            self.docs_tab_local()
            time.sleep(2)
            self.assert_doc()

        def docs_tab_land(self):
             # upload land regitry doc
            self.click(self.locators.upload_land_registry)                         
        
            time.sleep(3) 
            self.click(self.locators.doc_zone)      
                 
            time.sleep(3)            
            path_landrgstry= os.path.abspath(r'C:\\Users\\dell\\VSCode\\eap-tests\\Docs\\land.png') # file to be uploaded
            upload_files(path_landrgstry)
            time.sleep(3)
        
        #upload envirnoment doc
        def docs_tab_env(self):   
            self.click(self.locators.upload_env)             
            time.sleep(3)
            self.click(self.locators.doc_zone)                       
            time.sleep(5)
            path_env= os.path.abspath(r'C:\\Users\\dell\\VSCode\\eap-tests\\Docs\\env.png') # file to be uploaded
            upload_files(path_env)        
            time.sleep(3)
            
        def docs_tab_local(self): 
            self.click(self.locators.upload_local)           
            time.sleep(3)
            self.click(self.locators.doc_zone)                      
            time.sleep(5)            
            path_local= os.path.abspath(r'C:\\Users\\dell\\VSCode\\eap-tests\\Docs\\local.JPG') # file to be uploaded
            upload_files(path_local)    # upload local authority
            time.sleep(3)

        def assert_doc(self):
            self.try_action(self.locators.land_doc_check,print("Land document uploaded successfully"))             
            # Check for the 'Environment report' file
            self.try_action(self.locators.env_doc_check,print("Environment document uploaded successfully"))
            self.try_action(self.locators.local_doc_check,print("Local document uploaded successfully"))
                    