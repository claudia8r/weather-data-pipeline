from sqlalchemy import create_engine
from loguru import logger
from src.config import DB_PATH

# Save Dataframe in the database

def load(df):
    """Insert Dataframe in the 'weather' SQLite table."""

    engine = create_engine(DB_PATH)

    df.to_sql(
        name="weather",         # table name
        con=engine,
        if_exists="append",     # if exists, append rows (not remove)
        index=False,
    )
    logger.info(f" {len(df)} saved files in the database.")