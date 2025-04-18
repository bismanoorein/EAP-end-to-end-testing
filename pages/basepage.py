import json
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    def __init__(self, browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, 20)  # Default wait time (10 seconds)

     # wiat for presence of element
    def wait_for_element(self,locator):
         return self.wait.until(EC.presence_of_element_located(locator))
    
    def wait_for_elements(self,locator):
         return self.wait.until(EC.presence_of_all_elements_located(locator))
    
     # Wait for element to be clickable
    def wait_for_element_to_be_clickable(self, locator):
        """Waits for an element to be clickable."""
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_jquery_to_complete(self):
        return self.wait.until(lambda browser: browser.execute_script("return jQuery.active == 0"))


    # Click on an element
    def click(self, locator):
        """Waits for the element to be clickable and then clicks it."""
        element = self.wait_for_element_to_be_clickable(locator)
        element.click()

    # Type text into an input field
    def type(self, locator, val):
        element = self.wait_for_element(locator)
        element.clear()  # Clears any pre-existing text
        element.send_keys(str(val))

    # Get text from an element
    def get_text(self, locator):
        element = self.wait_for_element(locator)
        return element.text

    # Select an option from a dropdown (if needed)
    def select_from_dropdown(self, locator, option):
        from selenium.webdriver.support.ui import Select
        element = self.wait_for_element(locator)
        select = Select(element)
        select.select_by_visible_text(option)

    # Navigate to a specific URL
    def go_to_url(self, url):
        self.browser.get(url)
    
    def scroll_to(self,locator):
        element=self.wait_for_element(locator)
        actions = ActionChains(self)
        actions.scroll_by_amount(element)

    def try_action(self, action, *args, **kwargs):
        """
        A generic method to wrap actions in a try-catch block.
        - `action`: The function to execute (e.g., find_element, click).
        - `args`: Positional arguments for the action.
        - `kwargs`: Keyword arguments for the action.
        """
        try:
            return action(*args, **kwargs)
        except NoSuchElementException:
            print(f"Element not found: {args if args else kwargs}")
            return None
        except TimeoutException:
            print("Image not uploaded successfully")
            return None
        except Exception as e:
            print(f"An unexpected exception occurred: {e}")
            return None    
        
    def run_jquery(self,script):
        self.browser.execute_script(script)   

    def get_tab_confirmation_message(self, success_message_locator):
        try:
            confirmation_element = self.wait_for_element(success_message_locator)
            return confirmation_element.text
        except TimeoutException:
            print("Confirmation message not found within the timeout period.")
            return None     
    

    def open_add_property_page(self):
        """Navigate to the 'Post Free Ad' page."""
        base_url = self.browser.current_url
        add_prop_url = base_url + 'property-add/bG9jYXRpb24tdGFi'
        self.browser.get(add_prop_url)

    def open_page(self,url_slug):
        """Navigate to the 'requested' page."""
        base_url = self.browser.current_url
        add_prop_url = base_url + url_slug
        self.browser.get(add_prop_url)    

    def open_valuation_property_page(self):
        """Navigate to the 'Post Free Ad' page."""
        base_url = self.browser.current_url
        add_prop_url = base_url + 'property-add/valuation/bG9jYXRpb24tdGFi'
        self.browser.get(add_prop_url)
    
    def go_to_tab(self, tab_id):
        """Navigate to a tab using jQuery."""
        self.browser.execute_script(f"getDynamicSection('{tab_id}','')")
        self.wait.until(EC.presence_of_element_located((By.ID, tab_id)))

    def open_registration_page(self):
        """Navigate to the 'registration' page."""
        base_url = self.browser.current_url
        add_prop_url = base_url + 'property-add/bG9jYXRpb24tdGFi'
        self.browser.get(add_prop_url)

    def append_test_json_file(self, email,password,agent_account):            
        new_valid_login =  {
                            'email_address': email,
                            'password': password
                             }
        try:
         with open('configurations/test.json', 'r') as file:                    
                    data = json.load(file)
        except FileNotFoundError:                    
         data = {
                        "valid_logindetails": []    
                        }
           # Append new login details to respective lists of users 
        if agent_account==True:        
            data['valid_agent_logindetails'].append(new_valid_login)            
        else:
            data['valid_logindetails'].append(new_valid_login)    

                # Write updated data back to JSON
        with open('configurations/test.json', 'w') as file:                
                json.dump(data, file, indent=4)
    