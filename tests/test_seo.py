import time
import pytest
import requests
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from pages.seopage import  SEOClass
from tests.driverbasetest import BaseTest
from tests.conftest import prelogin_urls


@pytest.mark.usefixtures("setup_and_teardown","prelogin_urls")
class TestSEOTask(BaseTest): 
    @pytest.mark.order(15)   
    def test_check_titles(self,prelogin_urls: time.Any):
         filename = 'page_titles.csv'
         for url in prelogin_urls['prelogin_pages']:
             seo_page = SEOClass(self.browser)
             title = seo_page.get_page_title(url)
             print(f"Title: {title}")
             
            
             canonical_link = seo_page.get_canonical_link(url)
             if canonical_link!=url:
                  print(f"Both are same not same")
                  seo_page.save_to_csv(filename) 
                  print(f"Canonical Link: {canonical_link}",url)

             
             seo_page.check_forms(url)   
         
    @pytest.mark.order(16)
    def test_resendform(self,prelogin_urls: time.Any):     
         browser = self.browser                              
         for url in prelogin_urls['prelogin_pages']:
            browser.get(url) 
            # Getting current URL source code 
            get_title = browser.title 
            # Printing the title of this URL 
            print(get_title)            
                               
            try:
               forms = browser.find_elements(By.ID,"resendFform")
               if forms:
                   print(f"Found {len(forms)} form(s) on the page.")                
               else:
                   print("No forms found on the page.")               
            except NoSuchElementException:
               print("No forms found on the page.")

    @pytest.mark.order(17)       
    def test_canonicals(self,prelogin_urls: time.Any):
            browser=self.browser
                # List to hold report data
            
            for url in prelogin_urls['prelogin_pages']:              
               browser.get(url) 
               # Finding the canonical link element
               try:                
                   canonical_link = browser.find_element_by_xpath("//link[@rel='canonical']")
                
                  # Printing the canonical link URL
                   print(canonical_link.get_attribute('href'))
               except:
                  # If no canonical link is found, print a message
                    print("No canonical link found")

    @pytest.mark.order(18)        
    def test_page_load_time(self,prelogin_urls: time.Any):
            browser=self.browser
            browser.get("https://test.estateagentpower.com/")
                 
              
            performance_data = browser.execute_script("""
                    return window.performance.timing; """)

                # Calculate page load time
            page_load_time = performance_data['loadEventEnd'] - performance_data['navigationStart']

                # Print the page load time
            print(f"Page load time is {page_load_time / 1000:.2f} seconds")

                # Optionally, assert the page load time
            assert page_load_time < 5000, f"Page load time is too high: {page_load_time / 1000:.2f} seconds"
            




    @pytest.mark.order(19)
    def test_landing_page_properties(self):
         browser=self.browser
         #self.browser.get('https://test.estateagentpower.com/agency')
        #  # get all href links
         links=browser.find_elements(By.XPATH,"//*[@class='property-card-img']//a")
         for link in links:
          prop_url= link.get_attribute("href") 
         #prop_url='https://test.estateagentpower.com/agency'           
                   
         try:
                response = requests.get(prop_url)
                print(response)
                if response.status_code == 200:
                    print(f"Link {prop_url} is valid.")
                else:
                    print(f"Link {prop_url} returned status code {response.status_code}.")
         except requests.exceptions.RequestException as e:
                print(f"Link {prop_url} failed with error: {e}")

         