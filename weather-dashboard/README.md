# Weather Dashboard

A simple Flask web application that displays weather information for a given city using the OpenWeatherMap API.

## Setup

1. Install dependencies:
   ```
   python3 -m pip install -r requirements.txt
   ```

2. Get an API key from [OpenWeatherMap](https://openweathermap.org/api) (free tier available).

3. Create a `.env` file in the project root and add your API key:
   ```
   OPENWEATHER_API_KEY=your_api_key_here
   ```

4. Run the application:
   ```
   python3 app.py
   ```

5. Open your browser and go to `http://127.0.0.1:5000/`

## Features

- Enter a city name to get current weather information.
- Displays temperature, description, and weather icon.