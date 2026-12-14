import requests
import json
import csv
url = "https://archive-api.open-meteo.com/v1/archive"
headers  = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0",}
payload = {
    "latitude":"26.05942",
    "longitude":"119.198",
    "start_date":"2024-01-01",
    "end_date":"2024-12-01",
    "daily":"temperature_2m_mean,temperature_2m_max,temperature_2m_min,precipitation_sum,sunshine_duration",
    "hourly":"temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,cloud_cover,wind_speed_10m,shortwave_radiation,is_day,wind_direction_10m",
    "format":"json",
    "timeformat":"iso8601"
}
r = requests.get(url = url,params=payload,headers=headers)
data = r.json()
with open("福州历史天气hourly.csv","w",newline="",encoding="utf-8")as f:
    writer = csv.writer(f)
    writer.writerow(["时间","温度-两米","相对湿度-两米","体感温度","降水，雨 + 雪","天气代码","总云量","风速-10米","风向-10米","短波太阳辐射 GHI，即时","白天还是黑夜"])
    for i in range(0,8064):
        writer.writerow([
            data["hourly"]["time"][i],
            data["hourly"]["temperature_2m"][i],
            data["hourly"]["relative_humidity_2m"][i],
            data["hourly"]["apparent_temperature"][i],
            data["hourly"]["precipitation"][i],
            data["hourly"]["weather_code"][i],
            data["hourly"]["cloud_cover"][i],
            data["hourly"]["wind_speed_10m"][i],
            data["hourly"]["wind_direction_10m"][i],
            data["hourly"]["shortwave_radiation"][i],
            data["hourly"]["is_day"][i],
        ])
with open("福州历史天气daily.csv","w",newline="",encoding="utf-8")as d:
    writer = csv.writer(d)
    writer.writerow(["时间","平均温度-2米","最高温度-2米","最低温度-2米","降水量","日照时长"])
    for i in range(0,336):
        writer.writerow([
            data["daily"]["time"][i],
            data["daily"]["temperature_2m_mean"][i],
            data["daily"]["temperature_2m_max"][i],
            data["daily"]["temperature_2m_min"][i],
            data["daily"]["precipitation_sum"][i],
            data["daily"]["sunshine_duration"][i]

        ])