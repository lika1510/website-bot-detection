# Website Traffic Analytics & Bot Detection System

A Python-based data engineering pipeline that analyses website traffic, identifies automated crawlers, detects suspicious request patterns, and generates automated analytics reports.

## Project Overview

Websites receive traffic from human visitors, search engine crawlers, AI crawlers, and automated scripts. Distinguishing between these traffic sources is important for website analytics, data quality, and security monitoring.

This project implements an end-to-end batch data processing pipeline that ingests website traffic logs, validates and cleans records, classifies traffic, stores processed data in SQLite, and generates analytics reports.

## Key Features

- **Data Ingestion:** Reads website traffic records from CSV files using Pandas.
- **Data Cleaning:** Removes duplicate records and validates timestamps, IP addresses, HTTP status codes, and response sizes.
- **Bot Detection:** Identifies known crawlers using User-Agent patterns.
- **Suspicious Traffic Detection:** Flags automation tools and IP addresses with unusually high request frequency.
- **Traffic Classification:** Categorises requests into Human, Bot, and Suspicious.
- **Database Integration:** Stores processed records in an SQLite database.
- **SQL Analytics:** Uses SQL queries to analyse traffic distribution and active IP addresses.
- **Automated Reporting:** Generates CSV reports and visual analytics using Matplotlib.
- **Pipeline Automation:** Executes the complete workflow through a single Python command.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and cleaning |
| NumPy | Numerical computing dependency |
| SQLite | Database storage |
| SQL | Data querying and analytics |
| Matplotlib | Data visualisation |
| CSV | Input and report formats |
| Git & GitHub | Version control and project hosting |

## Project Architecture

```text
Raw Website Traffic CSV
          |
          v
    Data Ingestion
          |
          v
    Data Cleaning
          |
          v
    Bot Detection
          |
          v
    SQLite Database
          |
          v
    SQL Analytics
          |
          v
    Automated Reporting
          |
          +---- Traffic Summary CSV
          +---- Top IPs CSV
          +---- Suspicious Traffic CSV
          +---- Traffic Distribution Chart
          +---- Top IPs Chart
```

## Project Structure

```text
website-bot-detection/
│
├── data/
│   ├── traffic_logs.csv
│   └── traffic_analytics.db
│
├── src/
│   ├── data_ingestion.py
│   ├── data_cleaning.py
│   ├── bot_detection.py
│   ├── database.py
│   └── analytics.py
│
├── reports/
│   ├── traffic_summary.csv
│   ├── top_ips.csv
│   ├── suspicious_traffic.csv
│   ├── traffic_distribution.png
│   └── top_ips.png
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

The SQLite database is generated automatically when the pipeline runs and is excluded from version control.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/website-bot-detection.git

cd website-bot-detection
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

The application automatically executes the complete data processing pipeline.

## Sample Results

The demonstration dataset contains 25 website traffic records.

| Traffic Category | Records |
|---|---:|
| Human | 11 |
| Bot | 6 |
| Suspicious | 8 |
| **Total** | **25** |

### Generated Reports

The application generates:

- `traffic_summary.csv` – Traffic classification counts and percentages.
- `top_ips.csv` – Most active IP addresses.
- `suspicious_traffic.csv` – Records classified as suspicious.
- `traffic_distribution.png` – Visual representation of traffic categories.
- `top_ips.png` – Chart of the most active IP addresses.

## Detection Methodology

The system currently uses rule-based classification.

1. Known crawler User-Agent patterns such as Googlebot, Bingbot, and GPTBot are classified as Bot.
2. Automation tools such as curl and python-requests are flagged as Suspicious.
3. IP addresses generating five or more requests in the supplied dataset are flagged as Suspicious.
4. Other browser-like requests are classified as Human.

**Note:** These are demonstration rules, not definitive verification of visitor identity. User-Agent values can be spoofed, and request frequency is evaluated within the supplied batch dataset.

## Future Enhancements

- Machine learning-based bot classification.
- Real-time website traffic monitoring.
- IP reputation and domain attribution checks.
- FastAPI-based analytics endpoints.
- Interactive traffic analytics dashboard.
- Advanced anomaly detection.
- Cloud-based data pipeline deployment.

## Project Objective

The objective of this project is to demonstrate practical data engineering skills through data ingestion, validation, transformation, classification, database integration, SQL analytics, and automated reporting.

**Built using Python, Pandas, SQL, SQLite, and Matplotlib.**