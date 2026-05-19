from flight_tool import search_flights
from hotel_tool import search_hotels
from places_tool import search_places

print("Flights:", search_flights("Hyderabad", "Goa"))
print("Hotels:", search_hotels("Goa"))
print("Places:", search_places("Goa"))