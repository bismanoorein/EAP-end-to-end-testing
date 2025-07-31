import json
import os
import time
import pytest
import requests

@pytest.mark.usefixtures("setup_and_teardown")
class TestResponse:
    def test_reponse_code_of_pages(self) :
         path=os.path.abspath('C:\\Users\\dell\\VSCode\\eap-tests\\prelogin.txt')
         with open(path, "r") as file:
             urls = file.readlines()
         output_file=os.path.abspath('C:\\Users\\dell\\VSCode\\eap-tests\\response_url.txt')
         response_with_url = []
         for link in urls:           
            try:
                self.browser.get(link) 
                time.sleep(1)
                response = requests.get(link)         
                print(f"Link {link} returned status code {response.status_code}.")             
                response_with_url.append((link, response.status_code))                                               
            except requests.exceptions.RequestException as e:
                print(f"Link {link} failed with error: {e}")

            with open(output_file, "w", encoding="utf-8") as txt_file:
                for url, status in response_with_url:
                    txt_file.write(f"{url}, {status}\n")

    def test_convert_url(self):
        try:
            file=os.path.abspath('C:\\Users\\dell\\VSCode\\eap-tests\\urls.txt')
            with open(file, 'r', encoding='utf-8') as file:
               lines = file.readlines()  # Read the file line by line
                           
            urls = []           
            for line in lines:
                line = line.strip()  # Remove leading/trailing whitespace and newline chars
                if line.startswith("https://"):  
                    urls.append(line)

                # Add double quotes to each URL and convert to JSON format (optional)
                urls_json = json.dumps(urls, indent=4)              
               
                print(urls_json)                
                with open("cleaned_urls.json", "w") as json_file:
                    json_file.write(urls_json)
                print("URLs have been processed and saved to 'cleaned_urls.json'.")
        except FileNotFoundError:
                    print(f"File not found: ")
        except Exception as e:
                    print(f"An error occurred: {e}")
                