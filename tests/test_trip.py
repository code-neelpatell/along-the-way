import trip

def test_each_area_keeps_its_own_places():
    # Prepare
    my_trip = {"areas": []}
    areas = [
        {"name": "Area 1", "places": ["Place A"]},
        {"name": "Area 2", "places": ["Place A"]},
    ]

    # Call
    trip.add_areas(my_trip, areas)

    # Check
    assert len(my_trip['areas'][0]['places']) == 1
    assert my_trip['areas'][1]['places'][0]['name'] == "Place A"

def test_every_new_place_has_pending_status():
    my_trip = {"areas": []}
    areas = [
        {"name": "Area 1", "places": ["Place A", "Place B"]},
        {"name": "Area 2", "places": ["Place B"]},
    ]

    trip.add_areas(my_trip, areas)

    for area in my_trip['areas']:
        for place in area['places']:
            assert place['visit_status'] == 'pending'

def make_trip(*areas):
    """Build a test trip, each argument is one areas statuses"""
    trip_data = {"areas": []}
    place_count = 1
    for area_count, area in enumerate(areas, start=1):
        places = []
        for status in area:
            place_details = trip.new_place(f"Place {place_count}")
            place_details['visit_status'] = status
            places.append(place_details)
            place_count += 1
        trip_data['areas'].append({"name": f"Area {area_count}", "places": places})

    return trip_data

def test_next_place_from_all_pending():
    trip_data = make_trip(["pending", "pending"], ["pending"])
    area, place = trip.find_next_place(trip_data)

    assert area['name'] == "Area 1"
    assert place['name'] == "Place 1"

def test_next_place_from_some_skipped():
    trip_data = make_trip(["skipped", "pending"])
    area, place = trip.find_next_place(trip_data)

    assert area['name'] == "Area 1"
    assert place['name'] == "Place 2"

def test_next_place_from_some_visited():
    trip_data = make_trip(["completed", "completed"], ["completed", "pending"])
    area, place = trip.find_next_place(trip_data)

    assert area['name'] == "Area 2"
    assert place['name'] == "Place 4"

def test_finding_from_all_visited():
    trip_data = make_trip(["completed", "completed"], ["skipped"], ["completed"])
    area, place = trip.find_next_place(trip_data)

    assert area is None
    assert place is None

def test_mark_next_place_as_completed():
    trip_data = make_trip(["completed", "completed"], ["skipped", "pending"])
    trip.set_visit_status(trip_data, "completed")
    updated_place = trip_data['areas'][1]['places'][1]

    assert updated_place['visit_status'] == "completed"

def test_mark_next_place_as_skipped():
    trip_data = make_trip(["completed", "completed"], ["skipped", "pending"])
    trip.set_visit_status(trip_data, "skipped")
    updated_place = trip_data['areas'][1]['places'][1]

    assert updated_place['visit_status'] == "skipped"

def test_set_status_when_all_visited():
    trip_data = make_trip(["completed", "completed"], ["completed"])
    assert trip.set_visit_status(trip_data, "completed") is False

def test_can_undo_after_update_next_place_status():
    trip_data = make_trip(["completed", "completed"], ["skipped", "pending"])
    trip.set_visit_status(trip_data, "completed")

    assert trip_data['can_undo'] is True

def test_undo_last_completed_place():
    trip_data = make_trip(["completed", "skipped"], ["completed", "pending"])
    trip_data['can_undo'] = True

    assert trip.undo_last_place(trip_data)
    assert trip_data['areas'][1]['places'][0]['visit_status'] == "pending"

def test_undo_last_skipped_place():
    trip_data = make_trip(["completed", "skipped"], ["skipped", "pending"])
    trip_data['can_undo'] = True

    assert trip.undo_last_place(trip_data)
    assert trip_data['areas'][1]['places'][0]['visit_status'] == "pending"

def test_undo_last_visited_place_of_earlier_area():
    trip_data = make_trip(["completed", "skipped"], ["pending"])
    trip_data['can_undo'] = True

    assert trip.undo_last_place(trip_data)
    assert trip_data['areas'][0]['places'][1]['visit_status'] == "pending"

def test_all_visited_places():
    trip_data = make_trip(["completed", "skipped"], ["completed", "completed"])
    trip_data['can_undo'] = True

    assert trip.undo_last_place(trip_data)
    assert trip_data['areas'][1]['places'][1]['visit_status'] == "pending"

def test_all_pending_places():
    trip_data = make_trip(["pending", "pending"], ["pending", "pending"])
    trip_data['can_undo'] = True

    assert trip.undo_last_place(trip_data) is False

def test_undo_places_twice():
    trip_data = make_trip(["completed", "skipped"], ["completed", "completed"])
    trip_data['can_undo'] = True

    assert trip.undo_last_place(trip_data)
    assert trip_data['areas'][1]['places'][1]['visit_status'] == "pending"

    assert trip.undo_last_place(trip_data) is False

def test_mark_next_place_as_completed_with_details():
    trip_data = make_trip(["completed", "pending"])
    place_details = {
        "experience": None,
        "rating": 4.5,
        "place_expense": 0,
        "travel_expense": 500
    }
    trip.set_visit_status(trip_data, "completed", place_details)
    place_details.update({"name": "Place 2", "visit_status": "completed"})
    updated_place =trip_data['areas'][0]['places'][1]

    assert updated_place == place_details
    
def test_mark_next_place_as_skipped_with_details():
    trip_data = make_trip(["completed", "pending"])
    place_details = {
        "experience": None,
        "rating": None,
        "place_expense": None,
        "travel_expense": None
    }
    trip.set_visit_status(trip_data, "skipped")
    place_details.update({"name": "Place 2", "visit_status": "skipped"})
    updated_place = trip_data['areas'][0]['places'][1]
    print(updated_place, trip_data)

    assert updated_place == place_details

def test_undo_clear_details_and_days():
    trip_data = make_trip(["completed", "skipped"], ["pending"])
    trip_data['can_undo'] = True
    trip_data['areas'][0]['days_spent'] = 2

    trip.undo_last_place(trip_data)
    updated_place = trip_data['areas'][0]['places'][1]
    expected_place = {
        "name": "Place 2", 
        "visit_status": "pending",
        "experience": None,
        "rating": None,
        "place_expense": None,
        "travel_expense": None
    }

    assert trip_data['areas'][0]['days_spent'] is None
    assert updated_place == expected_place
    
    
