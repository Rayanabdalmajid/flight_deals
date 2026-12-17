import requests
import os
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

sheety_endpoint = "https://api.sheety.co/f7b642d6d2aa8e05dabe5017149de8e9/flights/prices"

class DataManager:
    def __init__(self):
        self.sheety_username = os.environ["SHEETY_USERNAME"]
        self.sheety_password = os.environ["SHEETY_PASSWORD"]
        self.basic = HTTPBasicAuth(username=self.sheety_username, password=self.sheety_password)
        self.destination_data = {}



    def get_destination_data(self):
        response = requests.get(url=sheety_endpoint, auth=self.basic)
        data = response.json()
        self.destination_data = data["prices"]
        return self.destination_data

    def update_price(self, row_id, new_price):
        new_data = {
            "price":{
                "lowestPrice": new_price
            }
        }
        update_response = requests.put(url=f"{sheety_endpoint}/{row_id}", json=new_data, auth=self.basic )
        print(update_response.status_code)
        print(update_response.text)
