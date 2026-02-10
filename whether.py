import streamlit as st
import requests
import pandas as pd
from datetime import datetime

API_KEY = "3f1b9a8c7d6e5f1234567890abcd"


st.title("🌦 Real-Time Weather Analytics Dashboard")

city = st.text_input("Enter City Name", "Chennai")

# ---------------------------
# Auto Refresh
# ---------------------------
st.caption("Updates every time you press the button (real-time data)")

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    return requests.get(url).json()


if st.button("Get Live Weather"):

    data = get_weather(city)

    if data["cod"] != "200":
        st.error("City not found ❌")

    else:
        # =========================
        # Current Weather
        # =========================
        current = data["list"][0]
        main = current["main"]
        wind = current["wind"]
        clouds = current["clouds"]
        weather = current["weather"][0]

        st.subheader("🌍 Current Weather Info")

        col1, col2, col3 = st.columns(3)

        col1.metric("Temperature", f"{main['temp']} °C")
        col2.metric("Feels Like", f"{main['feels_like']} °C")
        col3.metric("Humidity", f"{main['humidity']} %")

        col1.metric("Pressure", f"{main['pressure']} hPa")
        col2.metric("Wind Speed", f"{wind['speed']} m/s")
        col3.metric("Clouds", f"{clouds['all']} %")

        st.write("☁ Condition:", weather["description"])
        st.write("👁 Visibility:", current.get("visibility", "N/A"))

        # =========================
        # Sunrise / Sunset
        # =========================
        sunrise = datetime.fromtimestamp(data["city"]["sunrise"])
        sunset = datetime.fromtimestamp(data["city"]["sunset"])

        st.write("🌅 Sunrise:", sunrise.time())
        st.write("🌇 Sunset:", sunset.time())

        # =========================
        # Forecast Analytics
        # =========================
        temps, hum, wind_s, times = [], [], [], []

        for item in data["list"][:12]:
            temps.append(item["main"]["temp"])
            hum.append(item["main"]["humidity"])
            wind_s.append(item["wind"]["speed"])
            times.append(item["dt_txt"])

        df = pd.DataFrame({
            "Time": times,
            "Temp": temps,
            "Humidity": hum,
            "Wind": wind_s
        })

        st.subheader("📊 Forecast Data")
        st.dataframe(df)

        st.subheader("🌡 Temperature Trend")
        st.line_chart(df.set_index("Time")["Temp"])

        st.subheader("💧 Humidity Trend")
        st.line_chart(df.set_index("Time")["Humidity"])

        st.subheader("🌬 Wind Speed Trend")
        st.line_chart(df.set_index("Time")["Wind"])

        # =========================
        # Download CSV
        # =========================
        csv = df.to_csv(index=False)
        st.download_button("⬇ Download CSV", csv, "weather_data.csv", "text/csv")
