
# Tests transform() behaves as expected.
# Does not call the real API, we use mock data.
# python -m pytest tests


from src.transform import transform


# Mock data simulating what the API would return
MOCK_DATA = [
    {
        "city_name": "TestCity",
        "current": {
            "time":             "2024-01-15T12:00",
            "temperature_2m":   18.5,
            "wind_speed_10m":   12.0,
            "precipitation":    0.0,
        }
    }
]


def test_transform_returns_correct_columns():
    """DataFrame must have exactly these columns."""
    df = transform(MOCK_DATA)
    assert "city"          in df.columns
    assert "temperature_c" in df.columns
    assert "wind_kmh"      in df.columns


def test_transform_not_empty():
    """With valid data, the DataFrame must not be empty."""
    df = transform(MOCK_DATA)
    assert len(df) > 0


def test_transform_removes_nulls():
    """Rows with null values should be removed."""
    data_con_nulo = [{"city_name": "X", "current": {
        "time": "2024-01-15T12:00",
        "temperature_2m": None,   # null value
        "wind_speed_10m": 5.0,
        "precipitation": 0.0,
    }}]
    df = transform(data_con_nulo)
    assert len(df) == 0   # the row shoud be removed