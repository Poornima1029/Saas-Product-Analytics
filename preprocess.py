import pandas as pd
import numpy as np

# -------------------------
# REQUIRED DASHBOARD SCHEMA
# -------------------------

REQUIRED_COLUMNS = [
    "user_id",
    "signup_date",
    "last_active_date",
    "subscription_type",
    "country",
    "device_type",
    "session_count",
    "avg_session_duration",
    "feature_used",
    "feature_usage_count",
    "monthly_revenue",
    "payment_status",
    "churned",
    "churn_date"
]

# -------------------------
# HELPER FUNCTION
# -------------------------

def find_column(df, possible_names):
    for col in df.columns:
        for name in possible_names:
            if name.lower() in col.lower():
                return col
    return None


# -------------------------
# MAIN PREPROCESS FUNCTION
# -------------------------

def preprocess_uploaded_data(df):

    df = df.copy()

    # -------------------------
    # SMART COLUMN DETECTION
    # -------------------------

    mapping = {}

    mapping["user_id"] = find_column(df, ["user", "customer", "id"])
    mapping["signup_date"] = find_column(df, ["signup", "join", "created"])
    mapping["last_active_date"] = find_column(df, ["last", "active", "login"])
    mapping["subscription_type"] = find_column(df, ["plan", "subscription", "tier"])
    mapping["country"] = find_column(df, ["country", "region", "location"])
    mapping["device_type"] = find_column(df, ["device"])
    mapping["session_count"] = find_column(df, ["session"])
    mapping["avg_session_duration"] = find_column(df, ["duration", "time"])
    mapping["monthly_revenue"] = find_column(df, ["revenue", "amount", "price"])
    mapping["payment_status"] = find_column(df, ["status", "payment"])
    mapping["churned"] = find_column(df, ["churn", "cancel"])

    # Rename detected columns
    for target, source in mapping.items():
        if source is not None:
            df.rename(columns={source: target}, inplace=True)

    # -------------------------
    # CREATE MISSING COLUMNS
    # -------------------------

    if "user_id" not in df.columns:
        df["user_id"] = range(1, len(df)+1)

    if "signup_date" not in df.columns:
        df["signup_date"] = pd.Timestamp.today() - pd.to_timedelta(
            np.random.randint(30, 365, size=len(df)), unit="D"
        )

    if "last_active_date" not in df.columns:
        df["last_active_date"] = pd.Timestamp.today()

    if "subscription_type" not in df.columns:
        df["subscription_type"] = np.random.choice(
            ["Free", "Basic", "Premium"], len(df)
        )

    if "country" not in df.columns:
        df["country"] = "Unknown"

    if "device_type" not in df.columns:
        df["device_type"] = np.random.choice(
            ["Mobile", "Desktop", "Tablet"], len(df)
        )

    if "session_count" not in df.columns:
        df["session_count"] = np.random.randint(1, 20, len(df))

    if "avg_session_duration" not in df.columns:
        df["avg_session_duration"] = np.random.uniform(2, 30, len(df))

    if "feature_used" not in df.columns:
        df["feature_used"] = np.random.choice(
            ["Dashboard", "Reports", "Search", "Export", "AI Tool"], len(df)
        )

    if "feature_usage_count" not in df.columns:
        df["feature_usage_count"] = np.random.randint(1, 15, len(df))

    if "monthly_revenue" not in df.columns:
        df["monthly_revenue"] = np.random.choice([0, 20, 50, 100], len(df))

    if "payment_status" not in df.columns:
        df["payment_status"] = np.where(
            df["monthly_revenue"] > 0,
            "Active",
            "Cancelled"
        )

    if "churned" not in df.columns:
        df["churned"] = np.where(
            df["payment_status"] == "Cancelled",
            1,
            0
        )

    # -------------------------
    # CLEAN DATA TYPES
    # -------------------------

    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
    df["last_active_date"] = pd.to_datetime(df["last_active_date"], errors="coerce")

    df["session_count"] = pd.to_numeric(df["session_count"], errors="coerce").fillna(1)
    df["monthly_revenue"] = pd.to_numeric(df["monthly_revenue"], errors="coerce").fillna(0)
    df["churned"] = df["churned"].astype(int)

    # -------------------------
    # CREATE CHURN DATE
    # -------------------------

    df["churn_date"] = np.where(
        df["churned"] == 1,
        df["last_active_date"],
        pd.NaT
    )

    # -------------------------
    # FINAL COLUMN ORDER
    # -------------------------

    df = df[REQUIRED_COLUMNS]

    return df