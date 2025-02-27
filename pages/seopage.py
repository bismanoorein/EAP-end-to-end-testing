import os
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd

from pages.PostFreeAd.add_property import AddPropertyPage

class SEOClass:
    def __init__(self, driver):
        self.browser = driver
        self.data = []
    

        # Locators
        self.canonical_link_locator = (By.XPATH, "//link[@rel='canonical']")
        self.forms_locator = (By.ID, "resendFform")

    def get_page_title(self,url):
          self.browser.get(url)
          title=self.browser.title
          self.data.append({'URL': url, 'Title': title})
          return self.browser.title
          
          

    def check_forms(self,url):
        self.browser.get(url)
        try:
            forms = self.browser.find_elements(*self.forms_locator)
            if forms:
                return f"Found {len(forms)} form(s) on the page."
            else:
                return "No forms found on the page."
        except NoSuchElementException:
            return "No forms found on the page."

    def get_canonical_link(self,url):
        self.browser.get(url)
        try:
            element = self.browser.find_element(*self.canonical_link_locator)
            canonical_url=element.get_attribute('href')
            # Update the existing dictionary with the canonical URL
            for data in self.data:
                if data['URL'] == url:
                    data['Canonical'] = canonical_url
                    
            return canonical_url
        except NoSuchElementException:
            return "No canonical link found"
        
    def save_to_csv(self, filename):
        df = pd.DataFrame(self.data)
        if not os.path.isfile(filename):
            df.to_csv(filename, index=False)
        else:
            df.to_csv(filename, mode='a', header=False, index=False)
        print(f"Data saved to {filename}")
         

    def all_properties_page(self):
        add_prop=AddPropertyPage(self.browser) 
        add_prop.accept_cookies() 
        time.sleep(2)             
        next_arrow=WebDriverWait(self.browser,10).until(EC.presence_of_all_elements_located((By.XPATH,"//div[@class='col-12 inner-page latest-properties']/div[2]/div[2]/nav/nav/ul/li[contains(@class,'page-item')]/a[(not(contains(@rel,'next')))]")))
        count=len(next_arrow)
        print(count)
        time.sleep(2)
                 
        property_links=WebDriverWait(self.browser,10).until(EC.presence_of_all_elements_located((By.XPATH,"//div[@class='col-12 inner-page latest-properties']/div/div/div/div[2]/h4/a")))
        for link in property_links:
            title=link.text
            print(title)            
        #self.browser.execute_script('$(".page-link").trigger("click")')
        if next_arrow:                             
           next_arrow[-1].click()
           self.browser.execute_script('$(".page-link").trigger("click")')
         