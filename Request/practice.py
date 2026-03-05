import requests
import pandas as pd
url = "https://api.open-meteo.com/v1/forecast?latitude=51.51&longitude=-0.13&hourly=temperature_2m"
res = requests.get(url)
data = res.json()
# print(data)

# Extract hourly temperatures
hourly = data["hourly"]
latitude = data["latitude"]  # Top-level key
longitude = data["longitude"]
# Create DataFrame
df = pd.DataFrame({
    "time": hourly["time"],
    "temperature": hourly["temperature_2m"],
    "latitude": [latitude] * len(hourly["time"]),
    "longitude" : [longitude] * len(hourly["time"])  # Repeat for each row
})

print(df.head())
df.to_csv("weather_data.csv", index=False)
