"""
Project 05: Weather App with Live OpenWeather API

Features:
- Current weather: temperature, humidity, description, wind speed
- Five-day forecast
- Secure API key loading from .env
- Friendly handling for invalid cities, API-key errors, and network failures
- Short in-memory cache to reduce repeated API requests
"""

import os
import time
from datetime import datetime
from collections import defaultdict

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")
CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

REQUEST_TIMEOUT = 10
CACHE_SECONDS = 600  # Cache each city result for 10 minutes.
weather_cache = {}


def get_json(url, city):
    """Request JSON data from OpenWeather and return it, or None on failure."""
    if not API_KEY:
        print("API key is missing. Add OPENWEATHER_KEY to your .env file.")
        return None

    try:
        response = requests.get(
            url,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=REQUEST_TIMEOUT
        )

        if response.status_code == 404:
            print(f"City not found: {city}. Check the spelling and try again.")
            return None

        if response.status_code == 401:
            print("OpenWeather rejected the API key (401). Check your .env file.")
            print("A newly created API key may take some time to become active.")
            return None

        if response.status_code != 200:
            print(f"OpenWeather API error: HTTP {response.status_code}")
            return None

        return response.json()

    except requests.exceptions.Timeout:
        print("The weather request timed out. Please try again.")
    except requests.exceptions.RequestException as error:
        print(f"Network problem. Check your internet connection. Details: {error}")
    except ValueError:
        print("The API returned data that could not be read as JSON.")

    return None


def get_city_weather(city):
    """Get current conditions and forecast, using a short cache."""
    cache_key = city.strip().casefold()
    now = time.time()

    if cache_key in weather_cache:
        saved_time, saved_data = weather_cache[cache_key]
        if now - saved_time < CACHE_SECONDS:
            print("(Showing cached results to reduce API requests.)")
            return saved_data

    current = get_json(CURRENT_WEATHER_URL, city)
    if current is None:
        return None

    forecast = get_json(FORECAST_URL, city)
    if forecast is None:
        return None

    result = {"current": current, "forecast": forecast}
    weather_cache[cache_key] = (now, result)
    return result


def display_current_weather(data):
    """Safely display useful current-weather fields."""
    name = data.get("name", "Unknown city")
    main = data.get("main") or {}
    weather_list = data.get("weather") or [{}]
    wind = data.get("wind") or {}

    temperature = main.get("temp", "N/A")
    humidity = main.get("humidity", "N/A")
    description = weather_list[0].get("description", "N/A")
    wind_speed = wind.get("speed", "N/A")

    print("\n--- Current Weather ---")
    print(f"City        : {name}")
    print(f"Temperature : {temperature} °C")
    print(f"Humidity    : {humidity}%")
    print(f"Condition   : {str(description).title()}")
    print(f"Wind speed  : {wind_speed} m/s")


def select_daily_forecasts(forecast_data):
    """
    Select one forecast entry per date.
    Prefer the entry closest to 12:00 local forecast time.
    """
    entries_by_date = defaultdict(list)

    for entry in forecast_data.get("list", []):
        timestamp = entry.get("dt_txt")
        if not timestamp:
            continue

        try:
            forecast_time = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue

        entries_by_date[forecast_time.date()].append((forecast_time, entry))

    daily_entries = []
    for forecast_date in sorted(entries_by_date):
        entries = entries_by_date[forecast_date]
        chosen_time, chosen_entry = min(
            entries,
            key=lambda item: abs(
                item[0].hour * 60 + item[0].minute - 12 * 60
            )
        )
        daily_entries.append((chosen_time, chosen_entry))

    # The API's five-day forecast can include part of today.
    # Display up to five available calendar dates.
    return daily_entries[:5]


def display_forecast(forecast_data):
    """Display date, temperature, and condition for up to five days."""
    print("\n--- Five-Day Forecast ---")
    print(f"{'Date':<13} {'Temp (°C)':>12}  Condition")
    print("-" * 48)

    daily_entries = select_daily_forecasts(forecast_data)

    if not daily_entries:
        print("Forecast information is not available.")
        return

    for forecast_time, entry in daily_entries:
        main = entry.get("main") or {}
        weather_list = entry.get("weather") or [{}]
        temperature = main.get("temp", "N/A")
        description = weather_list[0].get("description", "N/A")

        print(
            f"{forecast_time.strftime('%Y-%m-%d'):<13} "
            f"{str(temperature):>12}  {str(description).title()}"
        )


def main():
    print("====================================")
    print("     LIVE WEATHER APP")
    print("====================================")
    print("Enter a city name to view its weather.")
    print("Press Enter without a city name to quit.")

    if not API_KEY:
        print("\nWarning: OPENWEATHER_KEY was not found.")
        print("Create a .env file using .env.example as a guide.")

    while True:
        city = input("\nCity: ").strip()

        if not city:
            print("Thank you for using the Weather App. Goodbye!")
            break

        result = get_city_weather(city)

        if result:
            display_current_weather(result["current"])
            display_forecast(result["forecast"])


if __name__ == "__main__":
    main()
"""
Project 05: Weather App with Live OpenWeather API

Features:
- Current weather: temperature, humidity, description, wind speed
- Five-day forecast
- Secure API key loading from .env
- Friendly handling for invalid cities, API-key errors, and network failures
- Short in-memory cache to reduce repeated API requests
"""

import os
import time
from datetime import datetime
from collections import defaultdict

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")
CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

REQUEST_TIMEOUT = 10
CACHE_SECONDS = 600  # Cache each city result for 10 minutes.
weather_cache = {}


def get_json(url, city):
    """Request JSON data from OpenWeather and return it, or None on failure."""
    if not API_KEY:
        print("API key is missing. Add OPENWEATHER_KEY to your .env file.")
        return None

    try:
        response = requests.get(
            url,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=REQUEST_TIMEOUT
        )

        if response.status_code == 404:
            print(f"City not found: {city}. Check the spelling and try again.")
            return None

        if response.status_code == 401:
            print("OpenWeather rejected the API key (401). Check your .env file.")
            print("A newly created API key may take some time to become active.")
            return None

        if response.status_code != 200:
            print(f"OpenWeather API error: HTTP {response.status_code}")
            return None

        return response.json()

    except requests.exceptions.Timeout:
        print("The weather request timed out. Please try again.")
    except requests.exceptions.RequestException as error:
        print(f"Network problem. Check your internet connection. Details: {error}")
    except ValueError:
        print("The API returned data that could not be read as JSON.")

    return None


def get_city_weather(city):
    """Get current conditions and forecast, using a short cache."""
    cache_key = city.strip().casefold()
    now = time.time()

    if cache_key in weather_cache:
        saved_time, saved_data = weather_cache[cache_key]
        if now - saved_time < CACHE_SECONDS:
            print("(Showing cached results to reduce API requests.)")
            return saved_data

    current = get_json(CURRENT_WEATHER_URL, city)
    if current is None:
        return None

    forecast = get_json(FORECAST_URL, city)
    if forecast is None:
        return None

    result = {"current": current, "forecast": forecast}
    weather_cache[cache_key] = (now, result)
    return result


def display_current_weather(data):
    """Safely display useful current-weather fields."""
    name = data.get("name", "Unknown city")
    main = data.get("main") or {}
    weather_list = data.get("weather") or [{}]
    wind = data.get("wind") or {}

    temperature = main.get("temp", "N/A")
    humidity = main.get("humidity", "N/A")
    description = weather_list[0].get("description", "N/A")
    wind_speed = wind.get("speed", "N/A")

    print("\n--- Current Weather ---")
    print(f"City        : {name}")
    print(f"Temperature : {temperature} °C")
    print(f"Humidity    : {humidity}%")
    print(f"Condition   : {str(description).title()}")
    print(f"Wind speed  : {wind_speed} m/s")


def select_daily_forecasts(forecast_data):
    """
    Select one forecast entry per date.
    Prefer the entry closest to 12:00 local forecast time.
    """
    entries_by_date = defaultdict(list)

    for entry in forecast_data.get("list", []):
        timestamp = entry.get("dt_txt")
        if not timestamp:
            continue

        try:
            forecast_time = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue

        entries_by_date[forecast_time.date()].append((forecast_time, entry))

    daily_entries = []
    for forecast_date in sorted(entries_by_date):
        entries = entries_by_date[forecast_date]
        chosen_time, chosen_entry = min(
            entries,
            key=lambda item: abs(
                item[0].hour * 60 + item[0].minute - 12 * 60
            )
        )
        daily_entries.append((chosen_time, chosen_entry))

    # The API's five-day forecast can include part of today.
    # Display up to five available calendar dates.
    return daily_entries[:5]


def display_forecast(forecast_data):
    """Display date, temperature, and condition for up to five days."""
    print("\n--- Five-Day Forecast ---")
    print(f"{'Date':<13} {'Temp (°C)':>12}  Condition")
    print("-" * 48)

    daily_entries = select_daily_forecasts(forecast_data)

    if not daily_entries:
        print("Forecast information is not available.")
        return

    for forecast_time, entry in daily_entries:
        main = entry.get("main") or {}
        weather_list = entry.get("weather") or [{}]
        temperature = main.get("temp", "N/A")
        description = weather_list[0].get("description", "N/A")

        print(
            f"{forecast_time.strftime('%Y-%m-%d'):<13} "
            f"{str(temperature):>12}  {str(description).title()}"
        )


def main():
    print("====================================")
    print("     LIVE WEATHER APP")
    print("====================================")
    print("Enter a city name to view its weather.")
    print("Press Enter without a city name to quit.")

    if not API_KEY:
        print("\nWarning: OPENWEATHER_KEY was not found.")
        print("Create a .env file using .env.example as a guide.")

    while True:
        city = input("\nCity: ").strip()

        if not city:
            print("Thank you for using the Weather App. Goodbye!")
            break

        result = get_city_weather(city)

        if result:
            display_current_weather(result["current"])
            display_forecast(result["forecast"])


if __name__ == "__main__":
    main()
