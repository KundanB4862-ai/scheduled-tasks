import requests
from twilio.rest import Client

LAT = "27.242519"
LON = "111.458649"
api_key = "37bebda66d768d7f2f228e2923a64340"
account_sid = "AC41c646a0f1923988ba0335c01e1f57cf"
auth_token = "bc0af841c7164b17cecdb1c6a3e1c138"

parameters = {
    "lat": LAT,
    "lon": LON,
    "appid":api_key,
    "cnt":4,
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameters)
response.raise_for_status()
data = response.json()

will_rain = False
for hour_data in data["list"]:
    rain_data = hour_data["weather"][0]["id"]
    if int(rain_data) < 700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body = "It's going to rain Today. Remember to bring an UMBRELLA '☂️'.",
        from_ = "whatsapp:+17372508034",
        to = "whatsapp:+918999591691",
        content_sid="HXfe5ab5f00277942d4d4200328b4d403c",
   )
    print(message.sid)
