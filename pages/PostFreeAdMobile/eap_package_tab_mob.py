import time
from pages.PostFreeAdMobile.locators_mob import AddPropertyLocatorsMob
from pages.basepage import BasePage
from pages.PostFreeAd.locators import AddPropertyLocators
from selenium.webdriver.support.ui import WebDriverWait

class EapPackage(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators_mob = AddPropertyLocatorsMob()
        self.wait=WebDriverWait(self.browser, 10)

    def is_loaded(self):
         """Verify EAP Package Tab is loaded."""
         return self.wait_for_element(self.locators_mob.success_message_eap_package)
   
    def accept_terms_and_continue(self):
        self.accept_infor_eap()
        self.accept_terms()        
        
        

    def accept_terms(self): 
        tandc=self.wait_for_element(self.locators_mob.consent_checkbox)
        self.browser.execute_script('arguments[0].click()',tandc)
        
        
    def accept_infor_eap(self):
        self.click(self.locators_mob.inform_eap)
        

    def submit_eap(self):
        submit_eap=self.wait_for_element(self.locators_mob.submit_eap)
        self.browser.execute_script('arguments[0].click()',submit_eap) 
        time.sleep(2)   

    def referred_property(self):
        referral_checkbox=self.wait_for_element(self.locators_mob.referral_checkbox)  
        self.browser.execute_script('arguments[0].click()',referral_checkbox)         
        refferal_code=self.wait_for_element(self.locators_mob.referral_code)  
        refferal_code.send_keys("EAPREF83")