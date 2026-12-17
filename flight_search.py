import os
import requests
from dotenv import load_dotenv


load_dotenv()

serp_endpoint = "https://serpapi.com/search"


class FlightSearch:
    def __init__(self):
        self.api_key = os.environ["SERP_API_KEY"]

    def check_flight(self, departure, arrival, out_date, return_date):

        parameters = {
        "engine": "google_flights",
        "departure_id": departure,
        "arrival_id": arrival,
        "outbound_date": out_date,
        "return_date": return_date,
        "currency": "USD",
        "api_key": self.api_key,
        }
        response = requests.get(url=serp_endpoint, params=parameters)

        if response.status_code != 200:
            print(f"check_flight() status code: {response.status_code}")
            return None


        data = response.json()
        if "error" in data:
            print(f"API ERROR: {data['error']}")
            return None


        return data


