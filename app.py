from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "213b4e95a0c256e1575a5d9ae41eac21"

@app.route('/', methods=['GET', 'POST'])
def home():

    weather = None
    forecast = []
    error = None

    if request.method == 'POST':

        city = request.form['city']

        # CURRENT WEATHER
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        # CHECK VALID CITY
        if str(data.get("cod")) == "200":

            weather = {
                "city": city,
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"],
                "description": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"]
            }

            # FORECAST
            forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
            forecast_response = requests.get(forecast_url)
            forecast_data = forecast_response.json()

            if str(forecast_data.get("cod")) == "200":

                for item in forecast_data["list"][:5]:

                    forecast.append({
                        "temp": item["main"]["temp"],
                        "description": item["weather"][0]["description"]
                    })

        else:
            error = "❌ City not found. Try again!"

    return render_template("index.html", weather=weather, forecast=forecast, error=error)


if __name__ == '__main__':
    app.run(debug=True)