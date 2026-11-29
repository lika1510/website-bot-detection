
import pandas as pd
import ipaddress

from data_ingestion import load_traffic_data


def is_valid_ip(ip):
    """Check whether an IP address is valid."""
    try:
        ipaddress.ip_address(str(ip))
        return True
    except ValueError:
        return False


def clean_traffic_data(df):

    print("\nStarting data cleaning...")

    # Create a copy of original data
    df = df.copy()

    original_count = len(df)

    # Remove duplicate records
    df = df.drop_duplicates()

    duplicates_removed = original_count - len(df)

    # Remove leading and trailing spaces
    for column in ["ip_address", "user_agent", "request_path"]:
        df[column] = df[column].astype("string").str.strip()

    # Convert timestamps into datetime format
    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    # Convert numeric columns
    df["status_code"] = pd.to_numeric(
        df["status_code"], errors="coerce"
    )

    df["response_size"] = pd.to_numeric(
        df["response_size"], errors="coerce"
    )

    # Identify valid IP addresses
    valid_ip = df["ip_address"].apply(
        lambda ip: is_valid_ip(ip) if pd.notna(ip) else False
    )

    # Identify valid records
    valid_records = (
        df["timestamp"].notna()
        & df["ip_address"].notna()
        & df["user_agent"].notna()
        & df["request_path"].notna()
        & df["status_code"].between(100, 599)
        & df["response_size"].ge(0)
        & valid_ip
    )

    invalid_count = (~valid_records).sum()

    # Keep only valid records
    df = df.loc[valid_records].copy()

    # Display cleaning report
    print("\nDATA CLEANING REPORT")
    print("----------------------")
    print("Original records:", original_count)
    print("Duplicates removed:", duplicates_removed)
    print("Invalid records removed:", invalid_count)
    print("Clean records:", len(df))

    print("\nCleaning completed successfully!")

    return df


if __name__ == "__main__":

    raw_data = load_traffic_data()

    cleaned_data = clean_traffic_data(raw_data)
