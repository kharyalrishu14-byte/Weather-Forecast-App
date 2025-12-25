import streamlit as st
import requests
from datetime import datetime
from openai import OpenAI


# PAGE STYLE 
st.set_page_config(page_title="Weather App", page_icon="⛅", layout="centered")

st.markdown("""
# 🌦 Weather Forecast App  
Accurate Weather + 8 Hour Forecast + 5 Days Forecast + AI Chatbot 
""", unsafe_allow_html=True)

# WeatherAPI key
WEATHER_KEY = "YOUR_API_KEY"
#OpenAI key
OPENAI_KEY = "YOU_OPENAI_KEY"

client = OpenAI(api_key=OPENAI_KEY)

#City input:
city = st.text_input("Enter City Name")

if city:

    # weather url and data request:
    url = f"http://api.weatherapi.com/v1/forecast.json?key={WEATHER_KEY}&q={city}&days=5&aqi=no&alerts=no"
    data = requests.get(url).json()

    if "error" not in data:

        #current weather:
           
        temp = data["current"]["temp_c"]
        if temp > 35:
            st.error("""Oh! It's too hot🥵
                      Stay Hydrated🥃""")
        elif temp <  5:
            st.info("""It's too cold!❄️
                     stay warm🧣🧤""")    
        elif temp < 15:
            st.warning("""Its quit cold chill😴
                        Wear some warm clothes🧥""")
        
        else:
            st.info("""Temperature is modrate🌤️
                     Enjoy😊""")    


        hum = data["current"]["humidity"]
        pres = data["current"]["pressure_mb"]
        desc = data["current"]["condition"]["text"]
        cond_text = desc.lower()

        if "clear" in cond_text or "sunny" in cond_text:
             emoji = "☀️"
        elif "rain" in cond_text:
             emoji =  "🌧️"
        elif "snow" in cond_text:
             emoji = "🌨️"
        elif "cloudy" in cond_text:
             emoji = "☁️"
        elif "partly" in cond_text:
             emoji = "⛅"
        elif "Thunder" in cond_text:
             emoji = "🌩️"
        elif "mist" in cond_text:
             emoji ="🌫️"    
        else:
             emoji = "🌍"

        st.subheader("🌤 Current Weather")
        st.success(f"""
        City: {city.capitalize()}  
        Temperature: {temp}°C  
        Humidity: {hum}% 
        Pressure: {pres} hPa  
        Condition: {desc} {emoji}
        """)

        # 8 Hour Forecast 
        st.subheader("⏳ Next 8 Hours")
        hours = data["forecast"]["forecastday"][0]["hour"]

        for hr in hours[:8]:
            time = hr["time"].split(" ")[1]
            t = hr["temp_c"]
            d = hr["condition"]["text"].lower()
            if "clear" in d or "sunny" in d:
                emoji = "☀️"
            elif "rain" in d:
                emoji =  "🌧️"
            elif "snow" in d:
                emoji = "🌨️"
            elif "cloudy" in d:
                emoji = "☁️"
            elif "partly" in d:
                emoji = "⛅"
            elif "Thunder" in d:
                emoji = "🌩️"
            elif "mist" in d:
                emoji ="🌫️"    
            else:
                emoji = "🌍"

            st.info(f"{time} → {t}°C  {emoji} ")

        #  5 Day Forecast 
        st.subheader("📅 Next 5 Days weather forecast")

        for day in data["forecast"]["forecastday"]:
            d = day["date"]
            avg = day["day"]["avgtemp_c"]
            cond = day["day"]["condition"]["text"]
            cond_text = cond.lower()

            if "clear" in cond_text or "sunny" in cond_text:
                emoji = "☀️"
            elif "rain" in cond_text:
                emoji =  "🌧️"
            elif "snow" in cond_text:
                emoji = "🌨️"
            elif "cloudy" in cond_text:
                emoji = "☁️"
            elif "partly" in cond_text:
                emoji = "⛅"
            elif "Thunder" in cond_text:
                emoji = "🌩️"
            elif "mist" in cond_text:
                emoji ="🌫️"    
            else:
                emoji = "🌍"


            day_name = datetime.strptime(d, "%Y-%m-%d").strftime("%A")


            st.warning(f"{day_name}: {avg}°C ({cond}) {emoji}")

      #Next day predicted weather
        st.subheader("🧐Tomorrow's Predicted Temperature")
        predicted_temp = temp - 1
        st.info(f"🌟 Tomorrow's Predicted Temp: {predicted_temp}°C")

    else:
        st.error("Oops!City not found!😕")



# AI CHATBOT 

st.markdown("---")
st.header("🤖 AI Weather Chatbot")

user_input = st.text_input("Ask anything...😎")

if user_input:

    prompt = f"""
You are a helpful weather assistant.

City: {city}ws3
Current temperature: {temp if city else 'N/A'}

User Question: {user_input}

If user asks:
- tomorrow's temperature → say today's temp -1
- should I travel → give friendly advice
- normal chat → talk normally
Keep reply friendly & simple.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    st.success(response.choices[0].message.content)


