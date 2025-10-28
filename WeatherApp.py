import os
import json
import requests


class WeatherApp:

    def __init__(self, KEY):
        self._KEY = KEY

    def get_weather(self, city: str ):
        try:
            url = f"https://api.weatherapi.com/v1/current.json?key={self._KEY}&q={city}&days=1&lang='ru'"
            with open('weather.json', 'w', encoding='utf-8') as f:
                json.dump(requests.get(url).json(), f, ensure_ascii=False, indent=4)
                return 'WeatherApp successfully updated'
        except Exception as e:
            return f'WeatherApp input error: {e}'



    def weather_output(self):
        try:
            with open('weather.json', 'r', encoding='utf-8') as f:
                answer = json.load(f)
            result = ''
            result += f'Погода в {answer['location']['name']} в регионе {answer['location']['region'] +'/'+answer['location']['country']} на {answer['location']['localtime']}' + '\n'
            result += f'@ На улице сейчас: {answer['current']['condition']['text']}' + '\n'
            result += f'@ Температура в цельсиях: {answer['current']['temp_c']}' + '\n'
            result += f'@ Скорость ветра в м\с: {(answer['current']['wind_kph'] / 3.6):.1f}' + '\n'
            result += f'@ Направление ветра: {answer['current']['wind_dir']}' + '\n'
            result += f'@ Влажность воздуха: {answer["current"]["humidity"]}%' + '\n'
            result += f'@ Процент облачности: {answer["current"]["cloud"]}%' + '\n'
            result += f'@ Давление в дюймах ртутного столба: {answer["current"]["pressure_in"]}' + '\n'
            os.remove('weather.json')
            return result
        except Exception as e:
            return f'WeatherApp output error: {e}'