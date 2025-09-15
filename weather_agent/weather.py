# !/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    ：2025/9/8 14:50
# @Author  : _Gy
# @File    : weather.py
# @Software: PyCharm
import requests
#
# def get_weather(city='Beijing',api_key='106c320b9eb57e2ad8616e7eae7b3c82'):
#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&lang=zh_cn&units=metric"
#     response = requests.get(url)
#
#
#     try:
#         data = response.json()
#         print(data)
#         weather_desc = data['weather'][0]['description']  # 天气描述
#         temp = data['main']['temp']  # 当前温度
#         feels_like = data['main']['feels_like']  # 体感温度
#         humidity = data['main']['humidity']  # 湿度
#
#         report = f"""
#         【今日天气播报】☀️
#         城市：{city}
#         天气：{weather_desc}
#         温度：{temp}°C （体感 {feels_like}°C）
#         湿度：{humidity}%
#         出行建议：{'今天很舒适，适合外出！' if temp > 20 and 'clear' in weather_desc else '注意保暖或带伞哦~'}
#         """
#     except Exception as e:
#         raise e
#     return report
# weather.py
import requests

CITY = 'Beijing'
API_KEY = '106c320b9eb57e2ad8616e7eae7b3c82'

def get_weather():
    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": CITY,
            "appid": API_KEY,
            "lang": "zh_cn",
            "units": "metric"
        }
        response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            return f"❌ 获取天气失败：HTTP {response.status_code}"

        data = response.json()
        w = data["weather"][0]["description"]
        t = data["main"]["temp"]
        h = data["main"]["humidity"]
        ws = data["wind"]["speed"]
        city = data["name"]

        return f"""
🌤 **今日天气**

📍 {city}
🌡 温度：{t:.1f}°C
💧 湿度：{h}%
🌬 风速：{ws} m/s
☁️ 天气：{w}

📅 {data['dt']}
        """.strip()
    except Exception as e:
        return f"❌ 获取天气失败：{e}"
