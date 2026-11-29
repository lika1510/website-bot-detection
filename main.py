
import sys
from pathlib import Path

# Add src directory to Python's module search path
BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

# Import project modules
from data_ingestion import load_traffic_data
from data_cleaning import clean_traffic_data
from bot_detection import detect_bots
from database import save_to_database
from analytics import generate_analytics


def run_pipeline():

    print("\n===================================")
    print(" AI-POWERED WEBSITE BOT DETECTION")
    print("===================================")

    try:

        # STEP 1: Data ingestion
        print("\n[STEP 1] DATA INGESTION")

        raw_data = load_traffic_data()

        # STEP 2: Data cleaning
        print("\n[STEP 2] DATA CLEANING")

        cleaned_data = clean_traffic_data(raw_data)

        # STEP 3: Bot detection
        print("\n[STEP 3] BOT DETECTION")

        classified_data = detect_bots(cleaned_data)

        # STEP 4: Database integration
        print("\n[STEP 4] DATABASE STORAGE")

        save_to_database(classified_data)

        # STEP 5: Analytics and reporting
        print("\n[STEP 5] ANALYTICS AND REPORTING")

        generate_analytics()

        print("\n===================================")
        print(" PIPELINE EXECUTED SUCCESSFULLY!")
        print("===================================")

        print("\nAll tasks completed:")
        print("1. Traffic data ingested")
        print("2. Data cleaned and validated")
        print("3. Bots detected and classified")
        print("4. Records stored in SQLite")
        print("5. Analytics reports generated")

    except Exception as error:

        print("\nPIPELINE FAILED!")
        print("Error:", error)

        raise


if __name__ == "__main__":

    run_pipeline()
