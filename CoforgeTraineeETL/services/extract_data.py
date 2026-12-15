import pandas as pd
from config.logger import logger

def extract_data(file_path):
    df=pd.read_csv(file_path)

    logger.info(f"Extracted {len(df)} records")

    return df
