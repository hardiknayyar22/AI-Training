import pandas as pd
from config.logger import logger
 
def save_data(df):
 
 
    df.to_csv(
    "data/cleaned_trainees.csv",
    index=False
    )
 
    logger.info("Cleaned csv file created")
 
    print("\n Cleaned csv file created successfully")
