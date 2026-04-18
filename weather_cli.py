import requests
import json
import os
import logging
from datetime import datetime
from collections import defaultdict

API_KEY = "6edc386d54dcb8141005cc64752dbfba"
CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"
CONFIG_FILE = "config.json"
CACHE_FILE = "cache.json"
LOG_FILE = "weather.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def wind_direction(deg):
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    ix = round(deg / 45) % 8
    return dirs[ix]

def get_location():
    try:
        res = requests.get("https://ipinfo.io", timeout=5).json()
        return res.get("city", "London")
    except Exception as e:
        logging.warning(f"Failed to detect location: {e}")
        return "London"

def save_json(file, data):
    with open(file, "w") as f:
        json.dump(data, f)

def load_json(file):
    if os.path.exists(file):
        with open(file) as f:
            return json.load(f)
    return {}

def fetch_weather(city, units="metric"):
    try:
        current = requests.get(
            CURRENT_URL,
            params={"q": city, "appid": API_KEY, "units": units},
            timeout=10
        )
        forecast = requests.get(
            FORECAST_URL,
            params={"q": city, "appid": API_KEY, "units": units},
            timeout=10
        )
    except requests.exceptions.Timeout:
        logging.error("API request timed out.")
        print("Network timeout. Please check your connection.")
        return None, None
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print("Unexpected error:", e)
        return None, None

    if current.status_code != 200:
        msg = current.json().get("message", "Unknown error")
        logging.warning(f"Failed to fetch current weather: {msg}")
        print(f"API error: {msg}")
        return None, None
    if forecast.status_code != 200:
        msg = forecast.json().get("message", "Unknown error")
        logging.warning(f"Failed to fetch forecast: {msg}")
        print(f"Could not get forecast: {msg}")
        return current.json(), None

    save_json(CACHE_FILE, {"current": current.json(), "forecast": forecast.json()})
    return current.json(), forecast.json()


def show_weather(city, units):
    current, forecast = fetch_weather(city, units)

    if not current and os.path.exists(CACHE_FILE):
        print("Using cached weather data (offline mode).")
        cache = load_json(CACHE_FILE)
        current, forecast = cache.get("current"), cache.get("forecast")

    if not current:
        print("No weather data available.")
        return

    country = current["sys"]["country"]
    desc = current["weather"][0]["description"].title()
    temp = current["main"]["temp"]
    feels = current["main"]["feels_like"]
    humidity = current["main"]["humidity"]
    wind = current["wind"]["speed"]
    wind_dir = wind_direction(current["wind"].get("deg", 0))
    sunrise = datetime.fromtimestamp(current["sys"]["sunrise"]).strftime("%H:%M")
    sunset = datetime.fromtimestamp(current["sys"]["sunset"]).strftime("%H:%M")
    unit_symbol = "°C" if units == "metric" else "°F"
    wind_unit = "m/s" if units == "metric" else "mph"

    print("\n" + "=" * 60)
    print(f"📍  Weather in {city}, {country}")
    print("=" * 60)
    print(f"{desc}")
    print(f"Temperature : {temp:.1f}{unit_symbol} (Feels like {feels:.1f}{unit_symbol})")
    print(f"Humidity    : {humidity}%")
    print(f"Wind        : {wind:.1f} {wind_unit} {wind_dir}")
    print(f"Sunrise     : {sunrise} | Sunset: {sunset}")
    print("=" * 60)

    if not forecast:
        print("No forecast data available.")
        return

    daily = defaultdict(list)
    for f in forecast["list"]:
        day = datetime.fromtimestamp(f["dt"]).strftime("%Y-%m-%d")
        daily[day].append(f["main"]["temp"])

    print("\n🗓️  5-Day Forecast Averages")
    print("-" * 60)
    for day, temps in list(daily.items())[:5]:
        avg = sum(temps) / len(temps)
        print(f"{day:<15} | Avg: {avg:>5.1f}{unit_symbol}  "
              f"Min: {min(temps):>5.1f}{unit_symbol}  "
              f"Max: {max(temps):>5.1f}{unit_symbol}")
    print("=" * 60 + "\n")

def main():
    print("\n🌤️  Advanced Weather CLI")
    print("=" * 60)

    config = load_json(CONFIG_FILE)
    default_city = config.get("city", get_location())
    default_units = config.get("units", "metric")

    city = input(f"City [{default_city}]: ").strip() or default_city
    units_choice = input("Units (C/F) [C]: ").strip().lower() or ("f" if default_units == "imperial" else "c")
    units = "imperial" if units_choice == "f" else "metric"

    save_json(CONFIG_FILE, {"city": city, "units": units})

    logging.info(f"Fetching weather for {city} ({units})")
    show_weather(city, units)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting. Goodbye!")
