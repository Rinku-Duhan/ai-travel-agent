import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

from tools.flight_tool import search_flights
from tools.hotel_tool import search_hotels
from tools.places_tool import search_places

def ask_gemini(prompt):
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )
    return response.text

def decide_tool(user_query):
    prompt = f"""
    You are a travel assistant.

    Decide which function to call:
    - flight → for flights
    - hotel → for hotels
    - places → for tourist places

    Only return one word: flight / hotel / places

    Query: {user_query}
    """

    return ask_gemini(prompt).strip().lower()


def extract_cities(query):
    words = query.split()

    cities = ["Delhi", "Goa", "Mumbai", "Bangalore", "Chennai", "Hyderabad", "Kolkata", "Jaipur"]

    found = [word for word in words if word in cities]

    if len(found) >= 2:
        return found[0], found[1]

    return None, None

def travel_agent(user_query):
    source, destination = extract_cities(user_query)

    tool = decide_tool(user_query)

    if tool == "flight" and source and destination:
        data = search_flights(source, destination)
        return ask_gemini(f"Explain these flight options nicely: {data}")

    elif tool == "hotel":
        data = search_hotels(destination or "Goa")
        return ask_gemini(f"Recommend best hotels: {data}")

    elif tool == "places":
        data = search_places(destination or "Goa")
        return ask_gemini(f"Suggest itinerary from: {data}")

    else:
        return ask_gemini(user_query)
    
print(travel_agent("I want to travel from Hyderabad to Goa"))
print(travel_agent("Suggest good hotels in Goa"))
print(travel_agent("What can I do in Goa for 3 days?"))