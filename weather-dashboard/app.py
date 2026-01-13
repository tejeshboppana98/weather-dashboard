from flask import Flask, render_template, request, redirect, url_for
import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/weather', methods=['GET', 'POST'])
def weather():
    # Handle direct access or page refresh
    if request.method == 'GET':
        return redirect(url_for('index'))

    city = request.form.get('city', '').strip()
    api_key = os.getenv('OPENWEATHER_API_KEY')

    print("CITY:", city)
    print("API KEY:", api_key)

    if not city or not api_key:
        return render_template('error.html', error="Missing city or API key")

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url)
    data = response.json()

    print("STATUS CODE:", response.status_code)
    print("API RESPONSE:", data)

    if response.status_code == 200:
        weather_info = {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'description': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon']
        }
        return render_template('weather.html', weather=weather_info)
    else:
        return render_template(
            'error.html',
            error=data.get('message', 'City not found. Please try again.')
        )

if __name__ == '__main__':
    app.run(debug=True)
