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

notification = NotificationManager()
search_flight = FlightSearch()

for destination in sheet_data:

    my_flights = search_flight.check_flight(
        departure="CAI",
        arrival= destination["iataCode"],
        out_date=tomorrow.strftime("%Y-%m-%d"),
        return_date=six_month_from_today.strftime("%Y-%m-%d")
    )

    cheap_flight = cheapest_flight(data=my_flights)
    print(f"{cheap_flight.arrival}: {cheap_flight.price}")
    if cheap_flight.price != "N/A" and cheap_flight.price < destination["lowestPrice"]:
        message = f"Only ${cheap_flight.price} to travel from {cheap_flight.departure} to {cheap_flight.arrival} from {cheap_flight.out_date} to {cheap_flight.return_date}"
        print(message)
        data_manager.update_price(destination["id"], cheap_flight.price)
        notification.send_email(message)





