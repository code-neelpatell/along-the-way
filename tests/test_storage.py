import pytest
import storage

def test_saved_data_loads_back(tmp_path):
    file = tmp_path / "trip.json"   # temporary file
    data = {"trip_name": "Goa"}

    storage.save_data(data, file)

    assert storage.load_data(file) == data

def test_load_data_fails_on_missing_file(tmp_path):
    FILENAME = "data/missing.json"

    assert storage.load_data(tmp_path / "missing.json") is None

def test_broken_file_raises_error(tmp_path):
    file = tmp_path / "trip.json"
    file.write_text("{abc", encoding="utf-8") # broken JSON

    with pytest.raises(ValueError):
        storage.load_data(file)