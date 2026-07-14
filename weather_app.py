import requests
import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

# Streamlit Page Configuration
st.set_page_config(page_title="Weather App", page_icon="⛅")

st.title("⛅ Weather App")
st.write("Enter a city name and click the button to fetch the weather data.")

# Check API Key
if not API_KEY:
    st.error("API Key not found! Please create a .env file and add:")
    st.code("WEATHER_API_KEY=your_api_key")
    st.stop()

# User Input
city = st.text_input("Enter City Name")

# Fetch Weather Button
if st.button("Fetch Weather Data"):

    if city.strip() == "":
        st.warning("Please enter a city name.")
    else:
        API_URL = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city.strip()}&appid={API_KEY}&units=metric"
        )

        try:
            response = requests.get(API_URL, timeout=10)

            if response.status_code == 200:
                data = response.json()

                name = data["name"]
                country = data["sys"]["country"]

                temperature = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                speed = data["wind"]["speed"]
                weather = data["weather"][0]["main"]

                # Weather Icon
                icons = {
                    "Clear": "☀️",
                    "Clouds": "☁️",
                    "Rain": "🌧️",
                    "Drizzle": "🌦️",
                    "Thunderstorm": "⛈️",
                    "Snow": "❄️",
                    "Mist": "🌫️",
                    "Haze": "🌫️",
                    "Fog": "🌫️"
                }

                weather_icon = icons.get(weather, "🌍")

                st.success("Weather data fetched successfully!")

                st.subheader(f"{weather_icon} {name}, {country}")

                col1, col2, col3, col4 = st.columns(4)

                col1.metric("🌡️ Temperature", f"{temperature} °C")
                col2.metric("🌀 Wind Speed", f"{speed} m/s")
                col3.metric("🌤️ Weather", weather)
                col4.metric("💧 Humidity", f"{humidity}%")

            elif response.status_code == 404:
                st.error("City not found. Please enter a valid city name.")

            else:
                st.error("Unable to fetch weather data. Please try again later.")

        except requests.exceptions.RequestException:
            st.error("Network error! Please check your internet connection.")