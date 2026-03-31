import requests
import datetime as dt
import smtplib
import time

MAIN_EMAIL = "Place Holder"
MY_PASSWORD = "Place Holder"
MY_LAT = 31.470441137499275
MY_LONG = 74.40966457718163
TIME_ZONE = "Asia/Karachi"

def send_email():
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=MAIN_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MAIN_EMAIL,
            to_addrs="ayyantahirkhan@gmail.com",
            msg="Subject:ISS Crossing\n\nThe ISS is over you look up!!"
            )

def iss_overhead():
    iss_url = "http://api.open-notify.org/iss-now.json"
    response_iss = requests.get(url=iss_url)
    response_iss.raise_for_status()

    latitude = float(response_iss.json()['iss_position']['latitude'])
    longitude = float(response_iss.json()['iss_position']['longitude'])

    iss_position = (latitude,longitude)
    
    if MY_LAT-5 <= iss_position[0] <= MY_LAT+5 and MY_LONG-5 <= iss_position[1] <= MY_LONG+5:
        return True

def is_night():
    dt = dt.datetime
    time_now = dt.now()

    sun_parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "tzid": TIME_ZONE,
        "formatted": 0
    }

    sun_pos_url = "https://api.sunrise-sunset.org/json"
    response_sun = requests.get(url=sun_pos_url,params=sun_parameters)
    response_sun.raise_for_status()
    data = response_sun.json()

    sunset_time = int(data['results']["sunset"].split("T")[1].split(":")[0])
    sunrise_time = int(data['results']["sunrise"].split("T")[1].split(":")[0])

    if time_now.hour >= sunset_time or time_now.hour <= sunrise_time:
         return True

while True:
    if iss_overhead() and is_night():
        send_email()
    time.sleep(60)