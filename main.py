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

            if storage.save_data(trip_data, FILENAME):
                print("✅ Your trip has been created.")
            else:
                print("Could not save your trip.")
        elif selection == 2:
            # Prints trip
            if not trip_data:
                print("No trip created yet.")
                continue

            ui.print_trip(trip_data)
        elif selection == 3:
            # Shows next place, updates status
            if not trip_data:
                print("No trip created yet.")
                continue

            area, place = trip.find_next_place(trip_data)
            # Checks if trip is completed
            if area is None:
                summary = trip.create_summary(trip_data)
                ui.print_summary(trip_data, summary)
                continue

            new_status = ui.ask_place_action(area, place)
            if new_status is not None:
                # Ask for completed place details
                if new_status == "completed":
                    place_details = ui.ask_place_details()
                else:
                    place_details = None
                # Updates details in place
                if trip.set_visit_status(trip_data, new_status, place_details):
                    # Asks for days spent on area (to completed area only)
                    if trip.is_area_finished(area):
                        # Checks if areas's all places were skipped
                        if trip.is_area_skipped(area):
                            days_spent = 0
                        else:
                            days_spent = ui.ask_days_spent(area)
                        # Adds days spent on area
                        trip.set_area_days_spent(area, days_spent)
                    # Saves data in file 
                    if storage.save_data(trip_data, FILENAME):
                        print(f"✅ {place['name']} marked as {new_status.title()}.")
                        # Checks if the trip is completed
                        if trip.find_next_place(trip_data) == (None, None):
                            ui.print_summary(trip_data, trip.create_summary(trip_data))
                    else:
                        print("Could not save the update.")
        elif selection == 4:
            # Undoes the last visited place
            if not trip_data:
                print("No trip created yet.")
                continue

            area, place = trip.find_last_visited_place(trip_data)
            if area is None:
                print("No place found to undo.")
                continue

            if ui.ask_undo_confirm(area, place):
                if trip.undo_last_place(trip_data):
                    if storage.save_data(trip_data, FILENAME):
                        print(f"✅ {place['name']} marked as Pending.")
                    else:
                        print("Could not save the update.")

        else:
            # Exits app
            print("Thank you for visiting us.")
            break

if __name__ == "__main__":
    main()
