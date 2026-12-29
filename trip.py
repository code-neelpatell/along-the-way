def create_trip(info):
    """Creates a trip with shared data"""
    return {**info, "can_undo": False, "areas": []}

def add_areas(trip, areas_list):
    """Adds areas info in the trip"""
    areas = []
    for area in areas_list:
        places = [] 
        area_info = {"name": area['name'], "days_spent": None}
        for place in area['places']:
            place_info = new_place(place)       
            places.append(place_info)
        area_info['places'] = places
        areas.append(area_info)

    trip['areas'] = areas

def new_place(name):
    """Returns a dict of place info"""
    return {
        "name": name,
        "visit_status": "pending",
        "experience": None,
        "rating": None,
        "place_expenses": None,
        "travel_expenses": None
    }

def find_next_place(trip):
    """Return (area, place) for the next pending place, or (None, None)."""
    for area in trip['areas']:
        for place in area['places']:
            if place['visit_status'] == "pending":
                return (area, place)

    return (None, None)

def set_visit_status(trip, new_status):
    """Updates the next visiting place status and return True, or False"""
    area, place = find_next_place(trip)
    if area is None:
        return False
    place['visit_status'] = new_status
    trip['can_undo'] = True

    return True

def find_last_visited_place(trip):
    """Returns (area, place) of last visited place, or (None, None)"""
    if trip.get('can_undo', False) is False:
        return (None, None)

    # Search backwards, First place that isn't pending is the last visited place
    for area in reversed(trip['areas']):
        for place in reversed(area['places']):
            if place['visit_status'] != "pending":
                return (area, place)

    return (None, None)

def undo_last_place(trip):
    """Marks last visited place as pending"""
    area, place = find_last_visited_place(trip)

    if area is None:
        return False
    
    place['visit_status'] = "pending"
    trip['can_undo'] = False
    return True
            