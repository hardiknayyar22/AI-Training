import pandas as pd
from config.logger import logger

def clean_data(df):
 
    df = df.copy()
 
    df = df.dropna(how = "all")
 
    df["trainee_id"] = df["trainee_id"].str.strip().str.upper()
 
    df["trainee_name"] = df["trainee_name"].str.strip().str.title()
 
    df["email"]= df["email"].str.strip().str.lower()
 
    df["city"]=df["city"].fillna("Unknown").str.strip().str.title()
 
    df["batch"]=df["batch"].str.strip().str.upper()
 
    df["joining_date"] = pd.to_datetime(
        df["joining_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
 
    numeric_columns = [
        "python_marks",
        "sql_marks",
        "fastapi_marks",
        "attendance",
        "assignment_marks"
    ]
 
    for column in numeric_columns:
 
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )
 
    duplicate_count = df.duplicated().sum()
 
    df = df.drop_duplicates()
 
    df = df.reset_index(drop=True)
 
    logger.info(f"Removed {duplicate_count} duplicates")
 
    logger.info("Data Cleaning Completed")
 
    return df
