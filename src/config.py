from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent.parent # .parent Current folder .parent.parent cd..
DB_PATH = f"sqlite:///{BASE_DIR}/database/weather.db" # SQLite (local) No config
LOGS_DIR = BASE_DIR / "logs"


# API
API_URL = "https://api.open-meteo.com/v1/forecast"

# Cities
CITIES = [
    {"name": "Barcelona", "latitude": 41.39, "longitude": 2.17},
    {"name": "Madrid",    "latitude": 40.42, "longitude": -3.70},
]

# Variables
WEATHER_VARIABLES = "temperature_2m,wind_speed_10m,precipitation,relative_humidity_2m"

# Server databases
"""
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "weather",
    "user": "postgres",
    "password": "postgres"
}
"""