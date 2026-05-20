import requests
import questionary

city = questionary.text("enter the city name: ").ask()

url2 = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&format=json"


response = requests.get(url2)

data = response.json()




ltd = data["results"][0]['latitude']
lng = data["results"][0]['longitude']



url = f"https://api.open-meteo.com/v1/forecast?latitude={ltd}&longitude={lng}&current_weather=true"

response = requests.get(url)
data = response.json()
print(data)

