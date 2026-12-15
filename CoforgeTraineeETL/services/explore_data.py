import pandas as pd
from config.logger import logger
def explore_data(df):
    print("\nFirst Five Records:")
    print(df.head())

    print("\nLast Five Records:")
    print(df.tail())

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn data types:")
    print(df.dtypes)

    print("\nDataset info:")
    df.info()

    print("\nStatistical description:")
    print(df.describe())

    print("\nMissing values:")
    print(df.isna().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())

    print("\nUnique trainee count city-wise:")
    print(df["city"].value_counts())

    logger.info("Data exploaration completed")
