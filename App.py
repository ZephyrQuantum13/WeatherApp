from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image

import requests



city = "Perm,RU"
api_key = "a913ebdf037f1d8554df51c7970f6685"







class AppScr(Screen):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.main_txt = Label(text = "Weather App", font_size=40)
        self.weathersTemp = Label(text="--°C", font_size=20)
        self.weathersCity = Label(text=f"city: {city}", font_size=20)
        self.descriptionTemp = Label(text="description: --", font_size = 20)
        self.weathersButton = Button(text='find out the weather',background_color=(0, 1, 0, 1), font_size=20)
        self.settingButton = Button(text='settings',background_color=(0, 1, 0, 1), font_size=20)
        self.weathersButton.bind(on_press=self.WeatherApi)

        Applayout = BoxLayout(orientation='vertical', spacing=10, padding=10)

        Applayout.add_widget(self.main_txt)
        Applayout.add_widget(self.weathersTemp)
        Applayout.add_widget(self.weathersCity)
        Applayout.add_widget(self.descriptionTemp)
        Applayout.add_widget(self.weathersButton)
        Applayout.add_widget(self.settingButton)

        self.add_widget(Applayout)


    def WeatherApi(self, instance):

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:                                                    
            main = data['main']
            weather = data['weather'][0]
            temp =  main['temp']
            description = weather['description']
            self.weathersTemp.text = f"{temp} °C"
            self.descriptionTemp.text = f"description: {description}"

        else:
            print("Ошибка получения данных")


class SettingSrc(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        settings_txt = Label(text = "Settings")


class WeatherApp(App):

    def build(self):
        sm = ScreenManager()
        sm.add_widget(AppScr(name = 'src1'))
        return sm

app = WeatherApp()
app.run()