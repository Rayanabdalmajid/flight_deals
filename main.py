from pprint import pprint
from data_manager import DataManager
from flight_search import FlightSearch
from datetime import datetime, timedelta
from flight_data import cheapest_flight
import requests_cache
from notification_manager import NotificationManager


# requests_cache.install_cache(
#     "flight_search_cache",
#     urls_expire_after = {
#         ".sheety.co": requests_cache.DO_NOT_CACHE,
#         "*": 3600,
#     }
# )


data_manager = DataManager()
sheet_data = data_manager.get_destination_data()
pprint(sheet_data)

today = datetime.now()
tomorrow = today + timedelta(days=1)
six_month_from_today = today + timedelta(days=182)

users_emails = data_manager.get_customer_emails()
emails = [item['whatIsYourEmail?'] for item in users_emails]


notification = NotificationManager()
search_flight = FlightSearch()

ORIGIN_CITY_IATA = "CAI"

for destination in sheet_data:
    print(f"Getting direct flights to {destination['city']}...")
    my_flight = search_flight.check_flights(
        origin_city_code= ORIGIN_CITY_IATA,
        destination_city_code= destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today,
    )


    cheapest_flight = find_cheapest_flight(my_flight, return_date=six_month_from_today.strftime("%Y-%m-%d"))
    message = (f"Only ${cheapest_flight.price} to fly from {ORIGIN_CITY_IATA} to {destination['iataCode']},"
               f" on {cheapest_flight.out_date} until {cheapest_flight.return_date}")


    if cheapest_flight.price == "N/A":
        stopover_flights = search_flight.check_flights(
            origin_city_code=ORIGIN_CITY_IATA,
            destination_city_code=destination["iataCode"],
            from_time=tomorrow,
            to_time=six_month_from_today,
            is_direct= False,
        )
        cheapest_flight = find_cheapest_flight(my_flight, return_date=six_month_from_today.strftime("%Y-%m-%d"))

    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination['lowestPrice']:
        data_manager.update_lowest_price(destination["id"], cheapest_flight.price)
        for email in emails:
            notification_manager.send_email(msg=message, recipient=email)





