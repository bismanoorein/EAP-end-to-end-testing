import datetime
import os
import random
import select
import time
import autoit
from selenium.webdriver.support.ui import Select
from typing import Self
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.common.exceptions import NoSuchElementException
from pages.PostFreeAd.add_property import AddPropertyPage
from utilities.util import availability_date, create_dob,generate_random_phone_number, upload_files
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver


class MyPropertiesPage:
    def __init__(self, driver):
        self.browser = driver
        self.url = "https://test.estateagentpower.com/property-add/bG9jYXRpb24tdGFi?mode=add"
        #self.url = "http://estateagentpower.test/property-add/bG9jYXRpb24tdGFi?mode=add"
    
    

        # Locators of My properties tab
        self.property_type = (By.ID, "listing-type-residential")
        self.save_and_next_button=(By.XPATH,"//button[@class='btn-warning  btn btn-rounded' and @id='saveProperty']")


        # Locators of drafted tab
        self.edit_button=(By.XPATH,"//div//a[@class='btn btn-warning btn-rounded btn-sm ']")


    def navigates_to_draft(self,url):
        self.browser.get(url)
        time.sleep(2) 
        edit=WebDriverWait(self.browser,10).until(EC.presence_of_all_elements_located(self.edit_button))
        print(edit)
        # Access the first element using index 0
        edit_first = edit[0]

        # Click on the first 'href' link (edit button)
        edit_first.click()
        
    def navigates_to_required_tab(self,url):
        self.browser.get(url)
        time.sleep(2)
        pending_steps=self.browser.find_element(By.XPATH,"//div//a[@class='btn btn-link text-danger my-2']")
        pending_steps-pending_steps.text
        print(pending_steps)
        self.browser.get(url)
        time.sleep(2) 
        edit=WebDriverWait(self.browser,10).until(EC.presence_of_all_elements_located(self.edit_button))
        print(edit)    
        

        
        