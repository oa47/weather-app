import requests
import customtkinter as screen
from PIL import Image
import os
from dotenv import load_dotenv

load_dotenv()



API_KEY = os.getenv("API_KEY")



app= screen.CTk()
app.title("Weather App")
app.geometry("500x500")


icons = {
    "Clear":screen.CTkImage(light_image=Image.open("icons/clear-sky.png"),size = (80,80)),
    "Clouds":screen.CTkImage(light_image=Image.open("icons/clouds.png"),size = (80,80)),
    "Rain":screen.CTkImage(light_image=Image.open("icons/heavy-rain.png"),size = (80,80)),
    "Snow":screen.CTkImage(light_image=Image.open("icons/snow.png"),size = (80,80)),
    "Mist":screen.CTkImage(light_image=Image.open("icons/mist.png"),size = (80,80))
}






title = screen.CTkLabel(app, text="Weather App ")
title.pack(pady=10)




def get_weather():

    city = user_input.get().strip()
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data.get("cod") == 200:

        weather_type = data["weather"][0]["main"]
        if weather_type in icons:
         icon_label.configure(image=icons[weather_type])
        else:
          icon_label.configure(image=None)

        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"].capitalize()
        weather_information.configure(text=f"{city}:\n Temperature: {temp}°C, \n weather Condition: {desc}")
    else:
        weather_information.configure(text="City not found!")
        #print("Full response:", data)  error response

    weather_type = data["weather"][0]["main"]
    if weather_type in icons:
         icon_label.configure(image=icons[weather_type])
    else:
          icon_label.configure(image=None)
    


user_input = screen.CTkEntry(app, placeholder_text="City/Country name")
user_input.pack(pady=20)


info_data = screen.CTkLabel(app, text="Weather information: ")
info_data.pack(pady=10)

icon_label = screen.CTkLabel(app, text="")
icon_label.pack(pady=10)

weather_information = screen.CTkLabel(app, text="",font=("Arial", 16, "italic"))
weather_information.pack(pady=10)


user_input.bind("<Return>",lambda event: get_weather())

search = screen.CTkButton(app, text="search", command=get_weather)
search.pack(padx=40, pady=40)









app.mainloop()