from flights import Flights

def flight_header():
    print("\n================== FLIGHT SCHEDULE ===================")
    print("Origin Destination Number Departure  Arrival  Duration")
    print("====== =========== ====== ========= ======== =========")

def flight_display(flight):
    print(f"{flight['origin']:<6} {flight['destination']:<11} {flight['flight_number']:<6} {flight['departure']:>9} {flight['arrival']:>8} {flight['duration']:>8}")

def main():
    flights = Flights()

    while True:
        print("\n1. Add flight")
        print("2. Get flight")
        print("3. Get all flights")
        print("4. Remove flight")
        print("9. Exit")

        choice = input("Enter choice: ")

        # Add Flight
        if choice == "1":
            origin = input("Origin: ")
            destination = input("Destination: ")
            flight_number = input("Flight Number: ")
            departure = input("Departure (HHMM): ")
            next_day = input("Arrives next day? (Y/N): ")
            arrival = input("Arrival (HHMM): ")

            if flights.add_flight(
                origin=origin,
                destination=destination,
                flight_number=flight_number,
                departure=departure,
                next_day=next_day,
                arrival=arrival,
            ):
                print("Flight added successfully.")
            else:
                print("Invalid time format. Use HHMM (e.g., 0930, 1745).")

        # Get Flight
        elif choice == "2":
            num = input("Enter flight number: ")
            flight = flights.get_flight(flight_number=num)

            if flight:
                flight_header()
                flight_display(flight)
            else:
                print("Flight not found.")

        # Get All Flights
        elif choice == "3":
            all_flights = flights.get_all_flights()

            if not all_flights:
                print("No flights available.")
            else:
                flight_header()
                for f in all_flights:
                    flight_display(f)

        # Remove Flight
        elif choice == "4":
            num = input("Enter flight number to remove: ")
            if flights.remove_flight(flight_number=num):
                print("Flight removed.")
            else:
                print("Flight not found.")

        # Exit
        elif choice == "9":
            print("Exiting program...")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()