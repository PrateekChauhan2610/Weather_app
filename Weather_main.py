from tkinter import *
import customtkinter
import requests
import time


def getWeather(event=None):  # Accept event for binding
    city = textField.get()
    api = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=06c921750b9a82d8f5d1294e1586276f"

    try:
        json_data = requests.get(api).json()
        condition = json_data['weather'][0]['main']
        temp = int(json_data['main']['temp'] - 273.15)
        min_temp = int(json_data['main']['temp_min'] - 273.15)
        max_temp = int(json_data['main']['temp_max'] - 273.15)
        pressure = json_data['main']['pressure']
        humidity = json_data['main']['humidity']
        wind = json_data['wind']['speed']
        timezone_offset = json_data['timezone']
        sunrise = time.strftime('%I:%M:%S', time.gmtime(json_data['sys']['sunrise'] + timezone_offset))
        sunset = time.strftime('%I:%M:%S', time.gmtime(json_data['sys']['sunset'] + timezone_offset))

        final_info = f"{condition}\n{temp}°C"
        final_data = (
            f"\nMin Temp: {min_temp}°C\nMax Temp: {max_temp}°C\nPressure: {pressure}\n"
            f"Humidity: {humidity}\nWind Speed: {wind}\nSunrise: {sunrise}\nSunset: {sunset}"
        )

        label1.configure(text=final_info)
        label2.configure(text=final_data)

    except Exception as e:
        label1.configure(text="Error")
        label2.configure(text="Could not retrieve data")

# UI Setup
customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")

root = customtkinter.CTk()
root.geometry("600x500")
root.title("Weather App")

f = ("poppins", 15, "bold")
t = ("poppins", 35, "bold")

textField = customtkinter.CTkEntry(root, placeholder_text='Enter the City', width=300, justify='center', font=t)
textField.pack(pady=20)
textField.focus()
textField.bind('<Return>', getWeather)

label1 = customtkinter.CTkLabel(root, text='', font=t)
label1.pack()
label2 = customtkinter.CTkLabel(root, text='', font=f)
label2.pack()

root.mainloop()