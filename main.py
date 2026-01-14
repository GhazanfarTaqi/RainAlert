import os
import requests
import smtplib as sp
import dotenv

dotenv.load_dotenv()
api_key = os.getenv("openWeather_api_key")
googlePass =  os.getenv("googlePass")
myEmail = os.getenv("myEmail")

parameter = {
    "q":"Toba Tek Singh",
    "appid":api_key,
    "cnt":4
}
r=requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameter)
weather_data = r.json()

will_rain = False
for item in weather_data["list"]:
    # print(item["weather"][0]["id"])
    code = item["weather"][0]["id"]
    if(int(code)<700):
        will_rain = True

with sp.SMTP("smtp.gmail.com") as connection:
    connection.starttls()
    connection.login(user=myEmail,password=googlePass)
    if(will_rain):
        connection.sendmail(
            from_addr=myEmail,
            to_addrs="ghazanfartaqi23@gmail.com",
            msg=f"Rain Alert!\n\nBring An Umberella With You today\n This is a Test Program"
            )
    else:
        connection.sendmail(
            from_addr=myEmail,
            to_addrs="ghazanfartaqi23@gmail.com",
            msg=f"Weather Today!\n\nAll Clear\n This is a Test Program"
            )
