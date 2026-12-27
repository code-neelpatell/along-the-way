def create_trip(info):
    """Creates a trip with shared data"""
    return {**info, "areas": []}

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