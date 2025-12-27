# NYC 311 Service Request Data Engineering & Analytics Project

## 📌 Overview
This project is an end-to-end **data engineering and analytics pipeline** built using the **NYC 311 Service Requests** public dataset. It demonstrates how large, messy, real-world data can be ingested via an API, cleaned and transformed using Python, stored in a cloud database (Supabase / PostgreSQL), and visualized using **Power BI**.

The project focuses on analyzing citizen-reported issues such as noise complaints, street conditions, sanitation problems, and service response times across New York City.

---

## 🏗️ Architecture

NYC 311 Open Data API
↓
Python ETL Pipeline (Extract → Transform → Load)
↓
Supabase (PostgreSQL)
↓
Power BI Dashboard


---

## 🛠️ Tech Stack
- **Python** – ETL pipeline development
- **NYC Open Data (Socrata API)** – Source of large unclean dataset
- **Supabase (PostgreSQL)** – Cloud-hosted relational database
- **SQL** – Data modeling, aggregation, and analytics
- **Power BI** – Interactive dashboards and reporting
- **Git & GitHub** – Version control and project publishing

---

## 📊 Dataset
- **Source:** NYC 311 Service Requests (Open Data)
- **Volume:** Millions of records
- **Data Challenges Addressed:**
  - Missing and null values
  - Mixed data types
  - Invalid latitude/longitude entries
  - Schema inconsistencies
  - Large file processing using chunked reads

---

## ⚙️ Features
- API-based data extraction with pagination
- Memory-efficient ETL using chunked processing
- Data cleaning and strict type enforcement
- Cloud database integration with Supabase
- SQL views optimized for BI performance
- Power BI dashboards including:
  - Complaint trends over time
  - Top complaint categories
  - Borough-wise complaint distribution
  - Average service resolution time analysis

---

## 📁 Project Structure
nyc-311-project/
│
├── etl/
│ ├── extract.py # Extract data from NYC 311 API
│ ├── transform.py # Clean and transform raw data
│ └── load.py # Load data into Supabase (Postgres)
│
├── sql/
│ ├── schema.sql # Database schema
│ └── views.sql # Analytics and Power BI views
│
├── powerbi/
│ └── dashboard_screenshots/
│
├── .gitignore
├── README.md


---

## 📈 Dashboard
The Power BI dashboard provides insights such as:
- Monthly complaint volume trends
- Most frequent complaint types
- Borough-level service demand
- Average resolution times by complaint category

> Note: Power BI `.pbix` files are intentionally excluded from version control due to size limits. Dashboard screenshots are included instead.

---

## 🚀 How to Run the Project
1. Clone the repository
2. Set up a Supabase PostgreSQL database
3. Configure database credentials in a `.env` file
4. Run the ETL pipeline in order:
   ```bash
   python extract.py
   python transform.py
   python load.py


