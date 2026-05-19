from google import genai

client = genai.Client(api_key="AIzaSyARGiZILU4SCTaVkSCeXBVkhxnDMQi_588")

response = client.models.generate_content(
    model="models/gemini-2.5-flash",
    contents="Plan a 3-day trip to Goa"
)

print(response.text)