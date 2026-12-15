import logging
from pathlib import Path

from services.extract_data import extract_data
from services.explore_data import explore_data
from services.clean_data import clean_data
from services.validate_data import validate_data
from services.transform_data import transform_data
from services.save import save_data
from services.load import load_data


logger = logging.getLogger(__name__)
data_file = Path(__file__).resolve().parent / "data" / "trainees.csv"


def main():
    try:
        logger.info("ETL Pipeline started")
        print("Coforge Trainee Performance ETL")

        df = extract_data(data_file)
        explore_data(df)

        cleaned_df = clean_data(df)
        validated_df = validate_data(cleaned_df)

        if validated_df.empty:
            logger.warning("No valid records available")
            print("No valid records available")
            return

        transformed_df = transform_data(validated_df)
        save_data(transformed_df)
        load_data(transformed_df)

        logger.info("ETL Pipeline completed")
        print("\nETL Pipeline completed Successfully")

    except FileNotFoundError:
        logger.exception("CSV file not found")
        print("CSV file not found")
    except Exception as error:
        logger.exception("ETL Pipeline Failed")
        print("Error:", error)


if __name__ == "__main__":
    main()
