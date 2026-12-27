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
            places.append({"name": f"Place {place_count}", "visit_status": status})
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

