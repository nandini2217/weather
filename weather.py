import requests
from datetime import datetime

# OpenWeatherMap API key
api_key = "f294ea74a0eecb7fd8e6555024bfd695"

# Function to convert UNIX time to readable time
def format_time(unix_time):
    return datetime.fromtimestamp(unix_time).strftime('%I:%M %p')

# Function to get and display weather data
def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        print(f"\n Error: {data.get('message', 'Unable to fetch data')}")
        return

    # Extracting relevant weather info
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    temp_min = data["main"]["temp_min"]
    temp_max = data["main"]["temp_max"]
    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]
    wind_speed = data["wind"]["speed"]
    condition = data["weather"][0]["main"]
    description = data["weather"][0]["description"].title()
    sunrise = format_time(data["sys"]["sunrise"])
    sunset = format_time(data["sys"]["sunset"])
    city_name = data["name"]

    # Displaying results
    print(f"Weather Report for {city_name}")
    print("-" * 40)
    print(f" Temperature     : {temp}°C")
    print(f" Feels Like      : {feels_like}°C")
    print(f" Min Temperature : {temp_min}°C")
    print(f" Max Temperature : {temp_max}°C")
    print(f" Humidity        : {humidity}%")
    print(f" Wind Speed      : {wind_speed} m/s")
    print(f" Pressure        : {pressure} hPa")
    print(f" Condition       : {condition} ({description})")
    print(f" Sunrise         : {sunrise}")
    print(f" Sunset          : {sunset}")
    print("-" * 40)

# Main program
def main():
    city = input("Enter city name: ").strip()
    get_weather(city)

if __name__ == "__main__":
    main()
