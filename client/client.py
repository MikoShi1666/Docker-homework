import requests
import time

while True:
    try:
        r = requests.get("http://my-app:5000/")
        print(f"yes! {r.text}")
    except Exception as e:
        print(f"No: {e}")
    time.sleep(10)
