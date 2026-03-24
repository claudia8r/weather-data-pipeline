from loguru import logger
from src.config import LOGS_DIR
from src.extract import extract_all
from src.transform import transform
from src.load import load


# Connect extract-transform-load
# python -m src.pipeline

logger.add(LOGS_DIR / "pipeline.log", rotation="1 week")


def run():
    logger.info("Starting pipeline")
    raw = extract_all()
    clean = transform(raw)
    load(clean)
    logger.info("Pipeline complete")

if __name__ == "__main__":
    run()