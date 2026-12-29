def print_header(text, level="section"):
    """Prints text with decorative line around"""
    if level == "main":
        print("=" * len(text))
        print(text)
        print("=" * len(text))
    else:
        print(text)
        print("-" * len(text))

def ask_valid_int(prompt, min_value=1):
    """Loop until gets positive integer, then return the value"""
    while True:
        try:
            val = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if val >= min_value:
            return val
        print(f"Please enter", f"{min_value} or a greater number." if min_value != 0 else "0 or a positive number.")

def ask_valid_float(prompt, min_value=1):
    """Loop until gets positive decimal, then return the value"""
    while True:
        try:
            val = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if val >= min_value:
            return val
        print(f"Please enter", f"{min_value} or a greater number." if min_value != 0 else "0 or a positive number.")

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
        print(f"{count}. {area['name']}", f"({days_spent} {'day' if days_spent == 1 else 'days'})" if days_spent is not None else "")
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
    place_expense = place['place_expense'] or 0
    travel_expense = place['travel_expense'] or 0

    print(f"-- {SYMBOLS[status]} {place['name']}", f" | ⭐ {rating}" if rating else "")
    if experience: print(f"{'':<3}✨ {experience}")
    if status == "completed": print(f"{'':<3}💵 {place_expense:,} | 🚕 {travel_expense:,}")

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
    
def ask_place_details():
    """Asks details of completed place, Returns dict"""
    print("Let's save your experience.")
    print()

    travel_expense = ask_valid_float("- How much you spent for travelling around the place? ", min_value=0)
    place_expense = ask_valid_float("- How much you spent for exploring the place? ", min_value=0)
    experience = input("- Want to share your review for the place?(Enter to skip) ").strip() or None
    rating = None
    max_rating_value = 5
    while True:
        val = input(f"- Want to rate the place?(Out of {max_rating_value}) ")
        if not val:
            break
        try:
            val = float(val)
            if val >= 1 and val <= max_rating_value:
                rating = val
                break
            print(f"Please rate between 1 - {max_rating_value}.")
        except ValueError:
            print("Please enter a number.")

    return {
        "place_expense": place_expense,
        "travel_expense": travel_expense,
        "experience": experience,
        "rating": rating
    }

def ask_days_spent(area):
    """Asks the total days spent in the given area, Returns count"""
    print()
    days_spent = ask_valid_int(f"How many days did you spend in '{area['name']}'? ", min_value=0)
    
    return days_spent

def print_summary(trip, summary):
    """Prints the trip summary, Returns None"""
    print("🎉 Trip completed!")
    print()

    heading = "Trip Summary".center(25, " ")
    print_header(heading, "main")
    print(f"{trip['starting_place']} -> {trip['destination']}")
    print()

    print(f"{'Places visited':<17}: {summary['completed']}")
    print(f"{'Places skipped':<17}: {summary['skipped']}")

    difference = summary['actual_days'] - trip['est_days']
    if difference > 0:
        note = f"{difference} {'day' if difference == 1 else 'days'} more than planned"
    elif difference < 0:
        note = f"{abs(difference)} {'day' if abs(difference) == 1 else 'days'} less than planned"
    else:
        note = "as planned"
    print(f"{'Days':<17}: {summary['actual_days']} ({note})")
    print()

    print(f"{'Budget':<17}: {trip['budget']:,.0f}")
    print(f"{'Spent on places':<17}: {summary['place_total']:,.0f}")
    print(f"{'Spent on travel':<17}: {summary['travel_total']:,.0f}")
    print(f"{'Total spent':<17}: {summary['total_expense']:,.0f}")

    difference = summary['total_expense'] - trip['budget']
    if difference > 0:
        print(f"{'Over budget by':<17}: {difference:,.0f}")
    elif difference < 0:
        print(f"{'Under budget by':<17}: {abs(difference):,.0f}")
    else:
        print("Right on budget 🎯")
    print()

    print(f"{'Each person pays':<17}: {summary['per_head_expense']:,.0f}")
