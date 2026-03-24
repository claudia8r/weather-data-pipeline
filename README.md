# Weather Data Pipeline

An end-to-end ETL pipeline that gets real-time weather data from the Open-Meteo API, processes it with pandas, and saves it in a SQLite database.


## Project Structure

weather_pipeline/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── pipeline.py
│   └───config.py 
├── database/                 
├── logs/                           
├── Dockerfile          
├── docker-compose.yml  
└── requirements.txt    

## Arquitecture

Open Meteo API - extract.py - transform.py - load.py - weather.db


## Collected Data

Each run stores:

city → city name
temperature_c → temperature (°C)
humidity_pct → humidity (%)
wind_kmh → wind speed (km/h)
precipitation → rainfall (mm)
recorded_at → timestamp


## Installation

### Option 1: Python 

```bash
# 1. Clone repository
git clone https://github.com/claudia8r/weather-data-pipeline.git
cd weather-data-pipeline

# 2. Create a new environment and install dependencies
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Execute
python src/pipeline.py
```

### Option 2: Docker

```bash
docker compose up --build
```
