📊 SaaS Product Analytics Dashboard
🚀 Overview

The SaaS Product Analytics Dashboard is a schema-agnostic analytics engine built using Python and Streamlit. It enables SaaS businesses to analyze retention, churn, revenue, and user engagement metrics through dynamic data ingestion and interactive visualization.

This tool supports multi-file uploads and automatically standardizes arbitrary CSV structures into a unified analytics model, making it robust for real-world product data scenarios.

🎯 Problem Statement

SaaS companies rely heavily on:

User retention

Churn reduction

Revenue optimization

Subscription conversion

Feature engagement tracking

However, raw exported CSV data from CRMs, payment platforms, and analytics tools often:

Have inconsistent column names

Lack standardized schemas

Vary across reporting periods

Require manual cleaning before analysis

This project solves that problem by:

Automatically mapping uploaded datasets

Standardizing schema

Generating real-time product insights

Supporting business decision-making through visual analytics

✨ Key Features
📂 Multi-File Upload

Users can upload multiple CSV files simultaneously.
The system merges, standardizes, and deduplicates records intelligently.

🔄 Schema-Agnostic Ingestion

The preprocessing engine:

Detects similar column names automatically

Handles missing columns

Creates default values where needed

Normalizes churn and revenue fields

📊 Executive KPI Dashboard

Displays:

Total Users

Retention Rate

Churn Rate

ARPU

Revenue Metrics

📈 Cohort Retention Heatmap

Visualizes retention by signup cohort month, helping product teams analyze long-term user behavior patterns.

🔄 Conversion Funnel

Tracks:
Signup → Activated → Subscribed → Retained

Identifies drop-off stages in the user journey.

💰 Revenue Insights

Revenue by subscription tier

Revenue by country

ARPU analysis

🧠 Auto-Generated Insights

Dynamic insight text based on computed metrics to support decision-making.

📄 Exportable PDF Report

Generate and download an executive summary report for stakeholder sharing.

🛠 Tech Stack

Python

Streamlit

Pandas

NumPy

Plotly

ReportLab (PDF generation)

📷 Screenshots

Add screenshots after deployment.

Recommended images to include:

Executive Summary Dashboard

Revenue Breakdown Tab

Cohort Retention Heatmap

Conversion Funnel + Insights

To capture screenshots:

Run streamlit run app.py

Use Windows Snipping Tool / macOS Screenshot

Save images in a /screenshots folder

Add them like:

![Executive Dashboard](screenshots/executive_summary.png)
📈 Business Value

This dashboard helps SaaS businesses make decisions such as:

🔹 Retention Strategy

Identify weak cohorts

Detect early churn signals

Improve onboarding processes

🔹 Revenue Optimization

Analyze subscription performance

Identify high-value markets

Increase ARPU

🔹 Product Improvement

Detect activation drop-offs

Analyze engagement behavior

Prioritize high-impact features

🔹 Executive Reporting

Generate investor-ready summaries

Export structured reports

Provide decision-support insights

🚀 How to Run Locally
git clone https://github.com/Poornima1029/Saas-Product-Analytics
cd Saas-Product-Analytics
pip install -r requirements.txt
streamlit run app.py
📂 Expected Dataset Fields

The system automatically standardizes uploaded CSV files into:

user_id

signup_date

last_active_date

subscription_type

country

device_type

session_count

avg_session_duration

feature_used

feature_usage_count

monthly_revenue

payment_status

churned

churn_date

Even if uploaded files use different naming conventions.

🧠 Future Enhancements (Planned)

Churn prediction model

User segmentation clustering

KPI comparison vs previous period

Data quality scoring

Advanced CLTV modeling

👩‍💻 Author

Vipparthi Poornima
Computer Science Undergraduate | Product & Analytics Enthusiast

📌 Deployment

Deployed on Streamlit Cloud (Add link after deployment)
