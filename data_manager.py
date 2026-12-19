import requests
import os
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

sheety_prices_endpoint = os.environ["ADD YOUR SHEETY PRICES ENDPOINT"]
sheety_users_endpoin = os.environ["ADD YOUR SHEETY USERS ENDPOINT"]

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

    def get_customer_emails(self):
        response = requests.get(url=sheety_users_endpoint,auth=self.basic)
        customers_data = response.json()['users']
        return customers_data
