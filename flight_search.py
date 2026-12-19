import os
import requests
from dotenv import load_dotenv


load_dotenv()

serp_endpoint = "https://serpapi.com/search"


class FlightSearch:
    def __init__(self):
        self.api_key = os.environ["SERP_API_KEY"]

    def check_flight(self, departure, arrival, out_date, return_date, is_direct = True):

        parameters = {
        "engine": "google_flights",
        "departure_id": departure,
        "arrival_id": arrival,
        "outbound_date": out_date,
        "return_date": return_date,
        "currency": "USD",
        "api_key": self.api_key,
        }

        if is_direct:
            parameters["stops"] = 1
        response = requests.get(url=serp_endpoint, params=parameters)

        if response.status_code != 200:
            print(f"check_flight() status code: {response.status_code}")
            return None

        data = response.json()
        
        if "error" in data:
            print(f"No direct flights to {destination_city_code}. Looking for indirect flights...")
            parameters["stops"] = 0
            response = requests.get(url=serp_endpoint, params=parameters)
            data = response.json()
            if "error" in data:
                print(f"API error: {data['error']}")
                return None


        return data


