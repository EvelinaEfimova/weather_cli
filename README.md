# Advanced Weather CLI App

A simple Python command-line weather application that fetches real-time weather data and a 5-day forecast using the OpenWeatherMap API.

## Project Overview
This project was created as part of a 4-week Python course to practice:
- Working with APIs and HTTP requests
- Handling and parsing JSON data
- Managing files, errors, and logging
- Building an interactive, real-world Python program

The app runs entirely in the terminal and can:
- Show current weather and a 5-day forecast
- Auto-detect or remember your city
- Work offline using cached data
- Log errors and API events for debugging

## How It Works
1. The app uses the requests library to get weather data from the OpenWeatherMap API.
2. It calls two endpoints:
   - /weather for current weather
   - /forecast for the 5-day forecast
3. Data is processed and displayed in the terminal:
   - Temperature, feels like, humidity, wind, sunrise and sunset
   - Forecast averages (min, max, and average for each day)
4. The user’s city and preferred units are stored in config.json.
5. If there’s no internet, it uses the last cached data from cache.json.

## Features
- Auto-detects location using ipinfo.io
- Saves user preferences (city and units)
- Offline mode using cached data
- Error handling for timeouts and bad responses
- Logs API calls and issues
- Displays 5-day forecast summary with average, min, and max temperatures

## Requirements
Only one external dependency is needed:
requests

Everything else (json, os, datetime, logging) comes with Python.

## How to Run
To run this project, follow these steps:

python3 -m venv venv
source venv/bin/activate
pip install requests
python3 weather_cli.py

Then follow the prompts:
City [London]: Paris
Units (C/F) [C]:

## Files
weather_cli.py   - main Python script  
config.json      - stores user preferences (city, units)  
cache.json       - keeps last successful API response  
weather.log      - logs events and errors  

## Example Output
Weather in Paris, FR
Temperature : 19.4°C (Feels like 18.9°C)
Humidity    : 61%
Wind        : 3.4 m/s NW
Sunrise     : 07:12 | Sunset: 18:43

5-Day Forecast Averages
2025-10-13 | Avg: 18.2°C  Min: 15.1°C  Max: 21.3°C
2025-10-14 | Avg: 17.7°C  Min: 14.9°C  Max: 20.4°C

## Logging Example
All logs are saved in weather.log:
2025-10-13 09:21:42,518 - INFO - Fetching weather for Paris (metric)
2025-10-13 09:21:43,021 - WARNING - Failed to detect location: Timeout

## Credits
OpenWeatherMap API - https://openweathermap.org/api  
ipinfo.io - for geolocation  
Developed by Evelina Efimova - Python Course Final Project
