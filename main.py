import storage
import ui
import trip

FILENAME = "data/trip_data.json"

def main():
    """Runs the menu until the user exits."""
    try:
        trip_data = storage.load_data(FILENAME)
    except ValueError:
        print("Your trip file is damaged. Please check it before continuing.")
        return

    while True:
        print()
        selection = ui.show_menu()
        print()

        if selection == 1:
            # Creates trip
            if trip_data:
                choice = ui.ask_valid_str("Replace your current trip?(y/n) ").lower()
                if choice == "n": continue
                if choice != "y": 
                    print("Please enter valid choice.")
                    continue

            info = ui.ask_trip_info()
            trip_data = trip.create_trip(info)
            areas = ui.ask_trip_places()
            trip.add_areas(trip_data, areas)

            if not storage.save_data(trip_data, FILENAME):
                print("Could not save your trip.")
        elif selection == 2:
            # Prints trip
            if not trip_data:
                print("No trip created yet.")
                continue

            ui.print_trip(trip_data)
        else:
            # Exits app
            print("Thank you for visiting us.")
            break

if __name__ == "__main__":
    main()
