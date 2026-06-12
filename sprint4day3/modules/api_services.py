import requests


class WeatherAPI:

    def get_weather(self, city):

        url = f"https://wttr.in/{city}?format=j1"

        data = requests.get(url).json()

        return data