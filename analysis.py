import pandas as pd

def revenue_by_subscription(df):
    return df.groupby("subscription_type")["monthly_revenue"].sum()

def revenue_by_country(df):
    return df.groupby("country")["monthly_revenue"].sum()

def feature_usage(df):
    return df.groupby("feature_used")["feature_usage_count"].sum()

def funnel_data(df):
    total = len(df)
    activated = len(df[df["session_count"] >= 3])
    subscribed = len(df[df["monthly_revenue"] > 0])
    retained = len(df[df["churned"] == 0])

    return {
        "Signup": total,
        "Activated": activated,
        "Subscribed": subscribed,
        "Retained": retained
    }