from dataclasses import dataclass
import datetime
import requests

@dataclass
class Flight():
    departure_airport_iata: str
    departure_airport_name: str
    departure_time_utc: datetime.time

    arrival_airport_iata: str
    arrival_airport_name: str
    arrival_time_utc: datetime.time

    airline_name: str
    aircraft_model: str

    @staticmethod
    def read_api_key() -> str:
        with open("key.txt", "r", encoding="utf-8") as key_file:
            key = key_file.read().strip()
        return key

    def __init__(self, flight_number, date) -> dict:
        api_key = self.read_api_key()
        url = f"https://aerodatabox.p.rapidapi.com/flights/number/{flight_number}/{date}?dateLocalRole=Both"
        headers = {
            "x-rapidapi-key": api_key,
            "x-rapidapi-host": "aerodatabox.p.rapidapi.com",
            "Content-Type": "application/json",
        }
        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()
        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError as error:
            raise ValueError(
                "The flight service returned an unreadable response. "
                "Check your API key and try again."
            ) from error

        if not data:
            raise ValueError("No flight found for that number/date.")

        departure = data[0].get("departure") or {}
        departure_airport = departure.get("airport") or {}
        self.departure_airport_iata = departure_airport.get("iata")
        self.departure_airport_name = departure_airport.get("name")
        self.departure_time_utc = (
            departure.get("scheduledTime") or departure.get("predictedTime") or {}
        ).get("utc")

        arrival = data[0].get("arrival") or {}
        arrival_airport = arrival.get("airport") or {}
        self.arrival_airport_iata = arrival_airport.get("iata")
        self.arrival_airport_name = arrival_airport.get("name")
        self.arrival_time_utc = (arrival.get("scheduledTime") or arrival.get("predictedTime")).get("utc")

        self.airline_name = (data[0].get("airline") or {}).get("name")
        self.aircraft_model = (data[0].get("aircraft") or {}).get("model")