
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

DB_FILE = BASE_DIR / "data" / "traffic_analytics.db"
REPORT_DIR = BASE_DIR / "reports"

# Create reports folder if it doesn't exist
REPORT_DIR.mkdir(exist_ok=True)


def generate_analytics():

    print("\nStarting analytics generation...")

    connection = sqlite3.connect(DB_FILE)

    try:

        # 1. Traffic distribution
        traffic_summary = pd.read_sql_query(
            """
            SELECT
                traffic_type,
                COUNT(*) AS total_requests
            FROM website_traffic
            GROUP BY traffic_type
            ORDER BY total_requests DESC
            """,
            connection
        )

        # 2. Total requests
        total_requests = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM website_traffic",
            connection
        ).iloc[0]["total"]

        # 3. Most active IP addresses
        top_ips = pd.read_sql_query(
            """
            SELECT
                ip_address,
                COUNT(*) AS request_count,
                MAX(traffic_type) AS traffic_type
            FROM website_traffic
            GROUP BY ip_address
            ORDER BY request_count DESC
            LIMIT 10
            """,
            connection
        )

        # 4. Suspicious traffic
        suspicious = pd.read_sql_query(
            """
            SELECT
                timestamp,
                ip_address,
                user_agent,
                request_path,
                request_count,
                detection_reason
            FROM website_traffic
            WHERE traffic_type = 'Suspicious'
            ORDER BY request_count DESC
            """,
            connection
        )

    finally:
        connection.close()

    # Calculate traffic percentages
    traffic_summary["percentage"] = (
        traffic_summary["total_requests"]
        / total_requests * 100
    ).round(2)

    # Calculate bot percentage
    bot_requests = traffic_summary.loc[
        traffic_summary["traffic_type"] == "Bot",
        "total_requests"
    ].sum()

    bot_percentage = (
        bot_requests / total_requests * 100
        if total_requests else 0
    )

    # Save CSV reports
    traffic_summary.to_csv(
        REPORT_DIR / "traffic_summary.csv",
        index=False
    )

    top_ips.to_csv(
        REPORT_DIR / "top_ips.csv",
        index=False
    )

    suspicious.to_csv(
        REPORT_DIR / "suspicious_traffic.csv",
        index=False
    )

    # 5. Traffic distribution chart
    plt.figure(figsize=(8, 5))

    plt.bar(
        traffic_summary["traffic_type"],
        traffic_summary["total_requests"]
    )

    plt.title("Website Traffic Distribution")
    plt.xlabel("Traffic Category")
    plt.ylabel("Number of Requests")

    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "traffic_distribution.png"
    )

    plt.close()

    # 6. Top IP addresses chart
    plt.figure(figsize=(10, 5))

    plt.barh(
        top_ips["ip_address"],
        top_ips["request_count"]
    )

    plt.title("Top 10 Active IP Addresses")
    plt.xlabel("Number of Requests")
    plt.ylabel("IP Address")

    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "top_ips.png"
    )

    plt.close()

    # Display final analytics report
    print("\nWEBSITE TRAFFIC ANALYTICS REPORT")
    print("--------------------------------")

    print("Total Requests:", total_requests)

    print(
        "Bot Traffic Percentage:",
        round(bot_percentage, 2), "%"
    )

    print("\nTraffic Distribution:")
    print(traffic_summary.to_string(index=False))

    print("\nTop Active IP Addresses:")
    print(top_ips.to_string(index=False))

    print("\nSuspicious Requests:", len(suspicious))

    print("\nReports generated successfully!")
    print("Report directory:", REPORT_DIR)


if __name__ == "__main__":

    generate_analytics()
