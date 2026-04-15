import requests
import json
import os

# Create data folder if not exists
if not os.path.exists("data"):
    os.makedirs("data")

# API 1: Crypto
crypto_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
crypto_response = requests.get(crypto_url)
crypto_data = crypto_response.json()

# API 2: Weather (free demo API)
weather_url = "https://api.open-meteo.com/v1/forecast?latitude=31.5204&longitude=74.3587&current_weather=true"
weather_response = requests.get(weather_url)
weather_data = weather_response.json()

# Extract values
btc = crypto_data["bitcoin"]["usd"]
eth = crypto_data["ethereum"]["usd"]
temp = weather_data["current_weather"]["temperature"]

# Final structured data
final_data = {
    "crypto": {
        "bitcoin": btc,
        "ethereum": eth
    },
    "weather": {
        "temperature": temp
    }
}

# Print output
print("DATA COLLECTED:")
print(final_data)

# Save JSON file
with open("data/report.json", "w") as f:
    json.dump(final_data, f, indent=4)

print("Saved to data/report.json")
