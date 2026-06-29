import streamlit as st
from tools import get_weather

st.set_page_config(
    page_title="Weather Agent",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ AI Weather Agent")

st.write("Ask for the current weather of any city.")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    if city.strip() == "":
        st.warning("Please enter a city name.")

    else:

        weather = get_weather(city)

        if "error" in weather:
            st.error(weather["error"])

        else:

            st.success(f"Weather in {weather['city']}, {weather['country']}")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("🌡 Temperature", f"{weather['temperature']} °C")
                st.metric("🤗 Feels Like", f"{weather['feels_like']} °C")
                st.metric("💧 Humidity", f"{weather['humidity']} %")

            with col2:
                st.metric("🌬 Wind Speed", f"{weather['wind_speed']} m/s")
                st.metric("☁ Condition", weather["condition"])

            st.subheader("Recommendation")

            if weather["temperature"] > 35:
                st.info("Stay hydrated and avoid going out during peak afternoon.")

            elif "rain" in weather["condition"].lower():
                st.info("Carry an umbrella.")

            elif "cloud" in weather["condition"].lower():
                st.info("Pleasant weather today.")

            else:
                st.info("Have a great day!")