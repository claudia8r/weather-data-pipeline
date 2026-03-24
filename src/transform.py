import pandas as pd
from loguru import logger


# Convert JSON raw into a clean DataFrame

def transform(raw_data):
    """Convert JSON list into a clean Dataframe"""

    rows = []
    for raw in raw_data:
        current = raw["current"]
        rows.append({
                "city":               raw["city_name"],
                "temperature_c":  current["temperature_2m"],
                "humidity_pct":  current["relative_humidity_2m"],
                "wind_kmh":       current["wind_speed_10m"],
                "precipitation":  current["precipitation"],
                "recorded_at":    current["time"],

        })
    

  

    df = pd.DataFrame(rows)
    df["recorded_at"] = pd.to_datetime(df["recorded_at"])   # String to datetime
    df = df.dropna(subset=["city", "temperature_c"])        # Drop missing values
    logger.info(f"Transform complete: {len(df)} clean rows")
    return df