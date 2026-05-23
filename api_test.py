import requests
import requests_cache
import questionary
from rich.console import Console
from rich.panel import Panel



requests_cache.install_cache('global_cache', expire_after=60)

console = Console()


city = questionary.text("enter the city name: ").ask()


url2 = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&format=json"


response = requests.get(url2)

data = response.json()


wmo ={
    0 : "Clear sky ☀️",
    **dict.fromkeys([1,2,3],"Mainly clear, partly cloudy, and overcast ⛅"),
    **dict.fromkeys([61,63,65],"Rain 🌧️"),
    95 : "Thunderstorm ⛈️"
    
}



ltd = data["results"][0]['latitude']
lng = data["results"][0]['longitude']



url = f"https://api.open-meteo.com/v1/forecast?latitude={ltd}&longitude={lng}&current_weather=true"



response = requests.get(url)
data = response.json()

text = f"[bold cyan] Temperature: {data["current_weather"]["temperature"]}°C [/bold cyan] \n [bold yellow]Status:{wmo[data["current_weather"]["weathercode"]]} [/bold yellow] "
ui = Panel(text,title=f"[bold green] {city} [/bold green]", expand=False)


console.print(ui)
# print(wmo[data["current_weather"]["weathercode"]])