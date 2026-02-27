import pandas as pd

def calculate_dau(df):
    df['last_active_date'] = pd.to_datetime(df['last_active_date'])
    return df.groupby(df['last_active_date'].dt.date)['user_id'].nunique()

def calculate_mau(df):
    df['last_active_date'] = pd.to_datetime(df['last_active_date'])
    return df.groupby(df['last_active_date'].dt.to_period("M"))['user_id'].nunique()

def churn_rate(df):
    return round((df['churned'].sum() / len(df)) * 100, 2)

def retention_rate(df):
    return round(100 - churn_rate(df), 2)

def arpu(df):
    active_users = df[df['monthly_revenue'] > 0]
    if len(active_users) == 0:
        return 0
    return round(active_users['monthly_revenue'].sum() / len(active_users), 2)

def total_revenue(df):
    return df['monthly_revenue'].sum()