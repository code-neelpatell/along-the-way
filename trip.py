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
        "place_expense": None,
        "travel_expense": None
    }

def find_next_place(trip):
    """Return (area, place) for the next pending place, or (None, None)."""
    for area in trip['areas']:
        for place in area['places']:
            if place['visit_status'] == "pending":
                return (area, place)

    return (None, None)

def set_visit_status(trip, new_status, details=None):
    """Updates the next visiting place status and return True, or False"""
    area, place = find_next_place(trip)
    if area is None:
        return False
    
    place['visit_status'] = new_status
    trip['can_undo'] = True

    if details is not None:
        place['place_expense'] = details['place_expense']
        place['travel_expense'] = details['travel_expense']
        place['experience'] = details['experience']
        place['rating'] = details['rating']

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
    
    trip['can_undo'] = False
    area['days_spent'] = None
    place['visit_status'] = "pending"
    place['place_expense'] = place['travel_expense'] = place['experience'] = place['rating'] = None 
    return True

def is_area_finished(area):
    """Checks the area's all places are finished, Returns True/False"""
    return all(place['visit_status'] != 'pending' for place in area['places'])

def is_area_skipped(area):
    """Checks the finished area's all places are skipped, Returns True/False"""
    return all(place['visit_status'] == "skipped" for place in area['places'])

def set_area_days_spent(area, days):
    """Sets days spent on visiting the area, Returns None"""
    area['days_spent'] = days

def create_summary(trip):
    """Calculates totals, Returns dict"""
    status_count = {"completed": 0, "skipped": 0}
    expense_total = {"place": 0, "travel": 0}
    actual_days = total_expense = 0

    for area in trip['areas']:
        # Counts actual days
        actual_days += area['days_spent']
        for place in area['places']:
            visit_status = place['visit_status']
            # Adds visit status count
            status_count[visit_status] = status_count.get(visit_status, 0) + 1
            # Calculates expenses total
            if visit_status == "completed":
                expense_total['place'] = expense_total.get('place', 0) + place['place_expense']
                expense_total['travel'] = expense_total.get('travel', 0) + place['travel_expense']

    total_expense = expense_total['place'] + expense_total['travel']
    per_head_expense = total_expense / trip['group_size']

    return {
        "completed": status_count['completed'],
        "skipped": status_count['skipped'],
        "actual_days": actual_days,
        "place_total": expense_total['place'],
        "travel_total": expense_total['travel'],
        "total_expense": total_expense,
        "per_head_expense": per_head_expense
    }
    
