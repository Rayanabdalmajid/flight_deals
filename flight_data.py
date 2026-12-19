
class FlightData:
    def __init__(self, price, departure, arrival, out_date, stops):
        self.price = price
        self.departure = departure
        self.arrival = arrival
        self.out_date = out_date
        self.stops = stops

def cheapest_flight(data):
    if data is None or (not data.get("best_flights") and not data.get("other_flights")):
        print("No flights found")
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A", "N/A")

    else:

        all_flights = data.get("best_flights", []) + data.get("other_flights", [])
        first_flight = all_flights[0]
        lowest_price = first_flight["price"]
        departure = first_flight["flights"][0]["departure_airport"]["id"]
        arrival = first_flight["flights"][0]["arrival_airport"]["id"]
        out_date = first_flight["flights"][0]["departure_airport"]["time"]
        nr_stops = len(first_flight["flights"]) - 1

        cheapest_flight = FlightData(lowest_price, departure, arrival, out_date, nr_stops)


        for flight in all_flights:
            try:
                price = flight["price"]
            except KeyError:
                print("No price data found")
                continue
            if price < lowest_price:
                lowest_price = price
                departure = flight["flights"][0]["departure_airport"]["id"]
                arrival = flight["flights"][0]["arrival_airport"]["id"]
                out_date = flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
                nr_stops = len(flight["flights"]) - 1
                cheapest_flight = FlightData(lowest_price,departure,arrival,out_date)
                
        print(f"Lowest price to {destination} is {lowest_price} USD")
        return cheapest_flight

