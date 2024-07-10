import pytest
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from pages.seopage import  SEO
from tests import BaseTest
from tests.BaseTest import BaseTest
from tests.conftest import prelogin_urls


@pytest.mark.usefixtures("setup_and_teardown","prelogin_urls")
class TestSEOTask(BaseTest): 

    @pytest.mark.usefixtures("setup_and_teardown","prelogin_urls")
    def test_check_titles(self,prelogin_urls):
         filename = 'page_titles.csv'
         for url in prelogin_urls['prelogin_pages']:
             seo_page = SEO(self.browser)
             title = seo_page.get_page_title(url)
             print(f"Title: {title}")
             seo_page.save_to_csv('page_titles.csv')
            
             canonical_link = seo_page.get_canonical_link(url)
             if canonical_link!=url:
                  print(f"Both are same not same")
                  print(f"Canonical Link: {canonical_link}",url)

             seo_page.save_to_csv(filename) 
             seo_page.check_forms(url)   
         

    def test_resendform(self,prelogin_urls):     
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
           
    def test_canonicals(self,prelogin_urls):
            browser=self.browser
            browser = self.browser
            # List to hold report data
            
            for url in prelogin_urls['prelogin_pages']:
               get_title = browser.title 
               browser.get(url) 
               # Finding the canonical link element
               try:                
                   canonical_link = browser.find_element_by_xpath("//link[@rel='canonical']")
                
                  # Printing the canonical link URL
                   print(canonical_link.get_attribute('href'))
               except:
                  # If no canonical link is found, print a message
                    print("No canonical link found")   
            
 
    


