
import sqlite3
import pandas as pd

from pathlib import Path

from bot_detection import detect_bots
from data_cleaning import clean_traffic_data
from data_ingestion import load_traffic_data


# Define database location
BASE_DIR = Path(__file__).resolve().parent.parent

DB_FILE = BASE_DIR / "data" / "traffic_analytics.db"


def save_to_database(df):

    print("\nConnecting to SQLite database...")

    # Connect to SQLite
    connection = sqlite3.connect(DB_FILE)

    try:
        # Store DataFrame as a SQL table
        df.to_sql(
            "website_traffic",
            connection,
            if_exists="replace",
            index=False
        )

        # Create an index for faster IP lookups
        connection.execute(
            """
            CREATE INDEX idx_ip_address
            ON website_traffic(ip_address)
            """
        )

        connection.commit()

        print("Database created successfully!")
        print("Records stored:", len(df))
        print("Database location:", DB_FILE)

    finally:
        connection.close()


def generate_sql_report():

    connection = sqlite3.connect(DB_FILE)

    try:
        query = """
        SELECT
            traffic_type,
            COUNT(*) AS total_requests
        FROM website_traffic
        GROUP BY traffic_type
        ORDER BY total_requests DESC
        """

        report = pd.read_sql_query(query, connection)

        print("\nSQL TRAFFIC REPORT")
        print("----------------------")
        print(report.to_string(index=False))

        # Total records
        total = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM website_traffic",
            connection
        )

        print("\nTotal database records:")
        print(total.iloc[0]["total"])

    finally:
        connection.close()


if __name__ == "__main__":

    # Run the complete processing pipeline
    raw_data = load_traffic_data()

    cleaned_data = clean_traffic_data(raw_data)

    classified_data = detect_bots(cleaned_data)

    # Save classified data
    save_to_database(classified_data)

    # Generate SQL report
    generate_sql_report()
