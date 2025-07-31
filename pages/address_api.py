import requests

class AddressAPI:
    def __init__(self, driver):
        self.browser = driver
        self.data = []
          

    def get_address_api(self,postcode):
        BASE_URL = "https://api.ideal-postcodes.co.uk/v1/postcodes/"
        API_KEY = "ak_md30ntw8vl2xlU4lKZwVFGSY7HdGl"  # Replace with your actual API key
        url=f"{BASE_URL}{postcode}?api_key={API_KEY}"
        print(url)
        response= requests.get(url)
        if response.status_code == 200:
            print( response.json())
            latitude = response.json().get('latitude')
            print("Latitude:", latitude)
            longitude = response.json().get('result', {}).get('longitude')  
            street= response.json().get('result', {}).get('thoroughfare')
            flat=  response.json().get('result', {}).get('dependent_locality')
            return {
                "latitude": latitude,
                "longitude": longitude,
                "street": street,
                "flat": flat
                
            }
                
        else:
            return {"error": "Unable to fetch address details"}

# if __name__ == "__main__":
#  postcode = "ID1 1QD"  # Example postcode
 #AddressAPI.get_address_api()     