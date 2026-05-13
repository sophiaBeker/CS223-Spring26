import json
from datetime import datetime, timedelta


class Flights:
    def __init__(self, filename="flights.json"):
        self.file = filename
        self.__flight_list = []

        try:
            with open(self.file, "r") as f:
                self.__flight_list = json.load(f)
        except FileNotFoundError:
            self.__flight_list = []

    def save_flight(self, filename=None):
        if filename is None:
            filename = self.file
        with open(filename, "w") as f:
            json.dump(self.__flight_list, f, indent=4)

    def format_time(self, *, flight_time):
        try:
            t = datetime.strptime(flight_time, "%H%M")
            return t.strftime("%I:%M%p").lstrip("0").lower()
        except ValueError:
            return None

    def duration(self, *, departure_time, arrival_time, next_day):
        dep = datetime.strptime(departure_time, "%H%M")
        arr = datetime.strptime(arrival_time, "%H%M")

        if next_day.upper() == "Y":
            arr += timedelta(days=1)

        diff = arr - dep

        total_minutes = diff.days * 24 * 60 + diff.seconds // 60
        hours = total_minutes // 60
        minutes = total_minutes % 60

        # Format without leading zero on hours
        return f"{hours}:{minutes:02d}"

    def format_flight(self, *, flight):
        formatted = {
            "origin": flight["origin"],
            "destination": flight["destination"],
            "flight_number": flight["flight_number"],
            "departure": self.format_time(flight_time=flight["departure"]),
            "arrival": self.format_time(flight_time=flight["arrival"]),
            "duration": self.duration(
                departure_time=flight["departure"],
                arrival_time=flight["arrival"],
                next_day=flight["next_day"],
            ),
        }

        if flight["next_day"].upper() == "Y":
            formatted["arrival"] = "+" + formatted["arrival"]

        return formatted

    def add_flight(self, *, origin, destination, flight_number, departure, next_day, arrival):
        # Validate time
        if self.format_time(flight_time=departure) is None or self.format_time(flight_time=arrival) is None:
            return None

        flight = {
            "origin": origin,
            "destination": destination,
            "flight_number": flight_number,
            "departure": departure,
            "next_day": next_day.upper(),
            "arrival": arrival,
        }

        self.__flight_list.append(flight)
        self.save_flight()

    def get_flight(self, *, flight_number=None):
        if flight_number is None:
            return None

        for f in self.__flight_list:
            if f["flight_number"] == flight_number:
                return self.format_flight(flight=f)
        return None

    def get_all_flights(self):
        return [self.format_flight(flight=f) for f in self.__flight_list]

    def remove_flight(self, *, flight_number):
        for f in self.__flight_list:
            if f["flight_number"] == flight_number:
                self.__flight_list.remove(f)
                self.save_flight()
                return