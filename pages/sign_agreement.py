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

class SIGNAGREEMENTPAGE:
    def __init__(self, driver):
        self.browser = driver


        self.Continue_agrmnt=(By.XPATH,"//div//button[@class='btn btn-primary click-to-accept-tou']")
        self.start=(By.XPATH,"//button[contains(@class, 'popover') and .//div[text()='Start']]")
        self.initials=(By.XPATH,"//div[@class='faux_field']")
        self.type_initials=(By.XPATH,"//div//input[@placeholder='Type your initials']")
        self.type_signature=(By.XPATH,"//div//input[@placeholder='Type your signature here']")
        self.initial_apply=(By.XPATH,"//div//button[@class='btn btn-primary apply']")
        self.next=(By.XPATH,"//button[contains(@class, 'popover') and .//div[text()='Next']]")
        self.next=(By.XPATH,"//button[contains(@class, 'popover') and .//div[text()='Next']]")
        self.click_sign=(By.XPATH,"//div//button[@class='btn btn-primary click-to-esign ']")
        self.sign_apply=(By.XPATH,"//div[@class='modal dc-signature-panel type show']//button[@class='btn btn-primary apply']")


    def sign_agremnt(self):        
        agrmnt=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.Continue_agrmnt))
        agrmnt.click()
       
        start=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.start))
        start.click()
        
        initials=WebDriverWait(self.browser,10).until(EC.presence_of_all_elements_located(self.initials))
        try:
            initials[0].click()   
                
            type_initial=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.type_initials))                 
            type_initial.send_keys("BN")
           
            apply=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.initial_apply))
            apply.click()
                    
            next=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.next))
            #self.browser.execute_script("arguments[0].scrollIntoView(true);", next)
            next.click()

            for idx, initial in enumerate(initials[1:4]):           
              initial.click() 
              time.sleep(1)
              next.click()           
            if len(initials)>4 :
              initials[4].click()
              input_type_signature=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.type_signature))
              input_type_signature.send_keys("BN")
              time.sleep(2)
              sign_apply=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.sign_apply))
              sign_apply.click() 
              print("Sent keys to the 4th initial.")
              click_to_sign=WebDriverWait(self.browser,10).until(EC.presence_of_element_located(self.click_sign))
              click_to_sign.click()


        except TimeoutException:
            print("Type initials step not required or element not found.")     
