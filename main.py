from telebot import TeleBot

import WeatherApp
import env


bot = TeleBot(env.TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, 'Привет, Я бот Погода!\nВведи команду /weather <Имя города> и я выведу тебе погоду на данны момент в данном регионе}')

@bot.message_handler(commands=['weather'])
def weather(message):
    try:
        result = ''
        w_app = WeatherApp.WeatherApp(env.KEY)
        city = message.text.split(' ')[1]
        bot.send_message(message.chat.id, w_app.get_weather(city))
        bot.send_message(message.chat.id, w_app.weather_output())
    except IndexError as e:
        bot.send_message(message.chat.id, 'В ИНСТРУКЦИИ ЧЕТКО УКАЗАННО\n'.capitalize() + 'НАПИСАТЬ ПОСЛЕ КОМАНДЫ ИМЯ ГОРОДА'.capitalize())


@bot.message_handler(commands=['160902'])
def lover(message):
    bot.send_message(message.chat.id, 'В этот день родилась прекрассная Дариша)')


if __name__ == '__main__':
    try:
        bot.infinity_polling()
    except KeyboardInterrupt:
        print('Bot stop polling!')