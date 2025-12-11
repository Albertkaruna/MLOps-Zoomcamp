import requests

ride = {
    "PULocationID": 1,
    "DOLocationID": 2,
    "trip_distance": 10,
}
url = 'http://0.0.0.0:9696/predict'
response = requests.post(url, json=ride)
print(f"Your trip duration is: {response.json()['duration']}")