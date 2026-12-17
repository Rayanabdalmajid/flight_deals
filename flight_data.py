
class FlightData:
    def __init__(self, price, departure, arrival, out_date):
        self.price = price
        self.departure = departure
        self.arrival = arrival
        self.out_date = out_date

def cheapest_flight(data):
    if data is None or (not data.get("best_flights") and not data.get("other_flights")):
        print("No flights found")
        return None

    else:

        all_flights = data.get("best_flights", []) + data.get("other_flights", [])
        first_flight = all_flights[0]
        lowest_price = first_flight["price"]
        departure = first_flight["flights"][0]["departure_airport"]["id"]
        arrival = first_flight["flights"][0]["arrival_airport"]["id"]
        out_date = first_flight["flights"][0]["departure_airport"]["time"]


        cheapest_flight = FlightData(lowest_price, departure, arrival, out_date)


        for flight in all_flights:
            price = flight["price"]
            if price < lowest_price:
                lowest_price = price
                departure = flight["flights"][0]["departure_airport"]["id"]
                arrival = flight["flights"][0]["arrival_airport"]["id"]
                out_date = flight["flights"][0]["departure_airport"]["time"]


        cheapest_flight = FlightData(lowest_price,departure,arrival,out_date)
        return cheapest_flight

