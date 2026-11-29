
import pandas as pd
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the CSV file location
DATA_FILE = BASE_DIR / "data" / "traffic_logs.csv"

# Required columns
REQUIRED_COLUMNS = [
    "timestamp",
    "ip_address",
    "user_agent",
    "request_path",
    "status_code",
    "response_size"
]


def load_traffic_data():

    print("Starting data ingestion...")

    # Check whether CSV exists
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"File not found: {DATA_FILE}")

    # Read CSV using Pandas
    df = pd.read_csv(DATA_FILE)

    print("CSV file loaded successfully!")

    # Validate required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    print("Column validation successful!")

    # Display dataset information
    print("\nDataset Information:")
    print("Total records:", len(df))
    print("Total columns:", len(df.columns))

    print("\nFirst 5 records:")
    print(df.head())

    return df


if __name__ == "__main__":
    load_traffic_data()
