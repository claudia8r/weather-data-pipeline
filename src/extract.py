import requests
from loguru import logger
from src.config import API_URL, CITIES, WEATHER_VARIABLES

# Ask data from API and return
# python -c "from src.extract import extract_all; print(extract_all())"

def fetch_city(city):
    """Calls the API for a given city and returns the weather data as JSON"""

    params = {
        "latitude":  city["latitude"],
        "longitude": city["longitude"],
        "current":   WEATHER_VARIABLES,
        "timezone":  "auto",
        }

    response = requests.get(API_URL, params=params, timeout=10)
    
    response.raise_for_status() # Stop if gets an error
    data = response.json()
    data["city_name"] = city["name"]
    logger.info(f"Data extracted: {city['name']}")

    return data

def extract_all():
    results = []
    for city in CITIES:
        try:
            results.append(fetch_city(city))
        except Exception as e:
            logger.warning(f"Error with {city['name']}: {e}")
    return results


if __name__ == "__main__":
    all_data = extract_all()
    print(f"Data: {len(all_data)} cities")

