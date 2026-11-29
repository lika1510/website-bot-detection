
import pandas as pd

from data_cleaning import clean_traffic_data
from data_ingestion import load_traffic_data


# Recognised search engine and AI crawlers
KNOWN_BOTS = [
    "googlebot",
    "bingbot",
    "gptbot",
]

# Common automation tools
AUTOMATION_AGENTS = [
    "curl",
    "python-requests",
    "scrapy",
]

# Demonstration threshold
REQUEST_THRESHOLD = 5


def detect_bots(df):

    print("\nStarting bot detection...")

    df = df.copy()

    # Convert User-Agent values to lowercase
    df["user_agent"] = (
        df["user_agent"].fillna("").str.lower()
    )

    # Count requests made by each IP address
    ip_request_counts = df["ip_address"].value_counts()

    df["request_count"] = (
        df["ip_address"].map(ip_request_counts)
    )

    # Identify known crawlers
    known_bot = df["user_agent"].apply(
        lambda agent: any(
            bot in agent for bot in KNOWN_BOTS
        )
    )

    # Identify automation tools
    automation = df["user_agent"].apply(
        lambda agent: any(
            tool in agent for tool in AUTOMATION_AGENTS
        )
    )

    # Identify high-frequency IP addresses
    high_frequency = (
        df["request_count"] >= REQUEST_THRESHOLD
    )

    # Classify traffic
    df["traffic_type"] = "Human"

    df.loc[known_bot, "traffic_type"] = "Bot"

    df.loc[
        automation | high_frequency,
        "traffic_type"
    ] = "Suspicious"

    # Explain why a record was classified
    df["detection_reason"] = "Normal browser traffic"

    df.loc[
        known_bot,
        "detection_reason"
    ] = "Recognised crawler"

    df.loc[
        automation,
        "detection_reason"
    ] = "Automation tool detected"

    df.loc[
        high_frequency,
        "detection_reason"
    ] = "High request frequency"

    # Display results
    print("\nBOT DETECTION REPORT")
    print("------------------------")

    print(
        df["traffic_type"].value_counts()
    )

    print("\nSample classified records:")

    print(
        df[
            [
                "ip_address",
                "user_agent",
                "request_count",
                "traffic_type",
                "detection_reason"
            ]
        ].to_string(index=False)
    )

    return df


if __name__ == "__main__":

    raw_data = load_traffic_data()

    cleaned_data = clean_traffic_data(raw_data)

    classified_data = detect_bots(cleaned_data)
