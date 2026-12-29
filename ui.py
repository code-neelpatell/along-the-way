def print_header(text, level="section"):
    """Prints text with decorative line around"""
    if level == "main":
        print("=" * len(text))
        print(text)
        print("=" * len(text))
    else:
        print(text)
        print("-" * len(text))

def ask_valid_int(prompt):
    """Loop until gets positive integer, then return the value"""
    while True:
        try:
            val = int(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if val > 0:
            return val
        print("Please enter a number greater than 0.")

def ask_valid_float(prompt):
    """Loop until gets positive decimal, then return the value"""
    while True:
        try:
            val = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if val > 0:
            return val
        print("Please enter a number greater than 0.")

def ask_valid_str(prompt):
    """Loop until gets non-empty text, then return the value"""
    while True:
        val = input(prompt).strip()
        if not val:
            print("Value can not be empty.")
            continue
        return val

def show_menu():
    """Shows app's main menu and return selection position"""
    OPTIONS = ["Create trip", "View trip", "Next place", "Undo last place", "Exit"]

    heading = "Menu".center(25, " ")
    print_header(heading, "main")
    for position, title in enumerate(OPTIONS, start=1):
        print(f"{position}. {title}")
    print()
    
    while True:
        selection = ask_valid_int("Select: ")
        if selection <= len(OPTIONS):
            return selection
        print("Please select a valid option.")

def ask_trip_info():
    """Gets info of the trip, then return it in dictionary"""
    print("Let's create your trip.")
    print()

    trip_name = ask_valid_str("- What do you want to call this trip? ")
    est_days = ask_valid_int("- How many days do you expect the trip to take? ")
    budget = ask_valid_float("- What is your budget? ")
    group_size = ask_valid_int("- What is your group size? ")
    starting_place = ask_valid_str("- Where are you starting from? ")
    destination = ask_valid_str("- What is your last stop? ")

    return {"trip_name": trip_name, "est_days": est_days, "budget": budget, "group_size": group_size, "starting_place": starting_place, "destination": destination}

def ask_trip_places():
    """Gets areas and places of the trip, then return it as list"""
    print()
    print("Let's add the areas to visit.")
    print("📍 Add an area first (e.g., Goa), then the places you want to visit inside it.")
    print("🛑 Type 'done' when you've finished adding area/place.")
    print()

    areas = []
    area_names = []
    while True:
        heading = f"Area {len(areas) + 1}: "
        val = ask_valid_str(heading)

        if val.lower() in area_names:
            print("Area already exists.")
            continue
        if val.lower() == "done":
            if not areas:
                print("You need to add at least one area.")
                continue
            return areas

        print("-" * len(heading + val))
        area_names.append(val.lower())
        place_names = ask_place_names()

        areas.append({"name": val, "places": place_names})
        print()

def ask_place_names():
    """Gets and collects places names, until user asks to stop"""
    place_names = []
    while True:
        val = ask_valid_str(f"Place {len(place_names) + 1}: ")
        if val.lower() == "done": 
            if not place_names:
                print("You need to add at least one place.")
                continue
            return place_names
        place_names.append(val)

def print_trip(trip):
    """Prints all the trip details"""
    heading = trip['trip_name'].center(25, " ")
    print_header(heading, "main")
    print(f"{'Route':<12}: {trip['starting_place']} -> {trip['destination']}")
    print(f"{'Est. days':<12}: {trip['est_days']}")
    print(f"{'Budget':<12}: {trip['budget']:,}")
    print(f"{'Group size':<12}: {trip['group_size']}")
    print()

    print_header("Areas to Visit")
    for count, area in enumerate(trip['areas'], start=1):
        days_spent = area['days_spent']
        print(f"{count}. {area['name']}", f"({days_spent} {'day' if days_spent == 1 else 'days'})" if days_spent else "")
        print()
        for place in area['places']:
            print_place(place)
            print()

def print_place(place):
    """Prints place details"""
    SYMBOLS = {"completed": "✅", "skipped": "⏭️ ", "pending": "⏳"}
    status = place['visit_status']
    experience = place['experience']
    rating = place['rating']
    place_expenses = place['place_expenses'] or 0
    travel_expenses = place['travel_expenses'] or 0

    print(f"-- {SYMBOLS[status]} {place['name']}", f" | ⭐ {rating}" if rating else "")
    if experience: print(f"{'':<3}✨ {experience}")
    if status == "completed": print(f"{'':<3}💵 {place_expenses:,} | 🚕 {travel_expenses:,}")

def ask_place_action(area, place):
    """Prints the next visiting place and gets its visit status, Return status or None"""
    print(f"Next place to visit: '{place['name']}' in {area['name']}")
    print()

    OPTIONS = ["completed", "skipped", "back"]
    print_header("Update status as:")
    for position, title in enumerate(OPTIONS, start=1):
        print(f"{position}. {title.title()}")
    print()

    while True:
        selection = ask_valid_int("Select: ")
        if selection <= len(OPTIONS):
            choice = OPTIONS[selection-1]
            return None if choice == "back" else choice
        print("Please select a valid option.")

def ask_undo_confirm(area, place):
    """Prints last visited place with its status and gets confirmation to undo, Return True or False"""
    print(f"Last visited place: '{place['name']}' in {area['name']}")
    print(f"Visit status: {place['visit_status'].title()}")
    print()

    while True:
        choice = ask_valid_str("Want to undo last place?(y/n) ").lower()
        if choice == "y":
            return True
        elif choice == "n":
            return False
        print("Please enter a valid choice.")
    
    