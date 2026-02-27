import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
from metrics import *
from analysis import *
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import Table
from reportlab.platypus import TableStyle
import io
from preprocess import preprocess_uploaded_data

st.set_page_config(page_title="SaaS Product Analytics", layout="wide")

# ------------------ PASTEL UI ------------------

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#fdfbfb,#ebedee);}
.hero-title {font-size:36px;font-weight:700;color:#6d28d9;text-align:center;}
.hero-sub {font-size:18px;color:#6b7280;text-align:center;margin-bottom:20px;}
.section-title {font-size:24px;font-weight:600;margin-top:40px;color:#374151;}
.metric-box {
    background:white;
    padding:20px;
    border-radius:14px;
    box-shadow:0 6px 15px rgba(0,0,0,0.06);
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero-title">SaaS Product Analytics Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Retention • Revenue • Cohorts • Insights</div>', unsafe_allow_html=True)

# ------------------ FILE UPLOAD ------------------

uploaded_files = st.file_uploader(
    "Upload one or more SaaS CSV files",
    type=["csv"],
    accept_multiple_files=True
)


if not uploaded_files:
    st.info("Upload at least one dataset to begin.")
    st.stop()

processed_dfs = []

for file in uploaded_files:
    try:
        temp_df = pd.read_csv(file)
        cleaned_df = preprocess_uploaded_data(temp_df)
        processed_dfs.append(cleaned_df)
    except Exception as e:
        st.warning(f"Error processing file {file.name}: {e}")

# Merge all files
df = pd.concat(processed_dfs, ignore_index=True)

# Remove duplicate users if any
df = df.drop_duplicates(subset=["user_id", "signup_date"])

# ------------------ FILTERS ------------------

col1, col2 = st.columns(2)
with col1:
    sub_filter = st.multiselect("Subscription Type",
                                df["subscription_type"].unique(),
                                default=df["subscription_type"].unique())
with col2:
    country_filter = st.multiselect("Country",
                                    df["country"].unique(),
                                    default=df["country"].unique())

df = df[(df["subscription_type"].isin(sub_filter)) &
        (df["country"].isin(country_filter))]

# ------------------ NAVIGATION TABS ------------------

tab1, tab2, tab3 = st.tabs(["Overview", "Revenue", "Retention"])

# =====================================================
# ==================== OVERVIEW =======================
# =====================================================

with tab1:

    st.markdown('<div class="section-title">Executive Summary</div>', unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("Total Users", len(df))
        st.markdown('</div>', unsafe_allow_html=True)

    with k2:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("Retention Rate (%)", retention_rate(df))
        st.markdown('</div>', unsafe_allow_html=True)

    with k3:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("Churn Rate (%)", churn_rate(df))
        st.markdown('</div>', unsafe_allow_html=True)

    with k4:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("ARPU ($)", arpu(df))
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Daily Active Users</div>', unsafe_allow_html=True)

    dau = calculate_dau(df)
    fig = px.line(dau, color_discrete_sequence=["#a5b4fc"])
    fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)

# =====================================================
# ==================== REVENUE ========================
# =====================================================

with tab2:

    st.markdown('<div class="section-title">Revenue Breakdown</div>', unsafe_allow_html=True)

    rev_sub = revenue_by_subscription(df)
    fig_rev = px.bar(rev_sub, color_discrete_sequence=["#f9a8d4"])
    fig_rev.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig_rev, use_container_width=True)

    st.markdown('<div class="section-title">Revenue by Country</div>', unsafe_allow_html=True)

    rev_country = revenue_by_country(df)
    fig_country = px.bar(rev_country, color_discrete_sequence=["#86efac"])
    fig_country.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig_country, use_container_width=True)

# =====================================================
# ==================== RETENTION ======================
# =====================================================

with tab3:

    st.markdown('<div class="section-title">Conversion Funnel</div>', unsafe_allow_html=True)

    funnel = funnel_data(df)
    fig_funnel = px.funnel(x=list(funnel.values()),
                           y=list(funnel.keys()),
                           color_discrete_sequence=["#fde68a"])
    fig_funnel.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig_funnel, use_container_width=True)


    # ---------------- COHORT ANALYSIS ----------------

st.markdown('<div class="section-title">Cohort Retention Heatmap</div>', unsafe_allow_html=True)

df["signup_date"] = pd.to_datetime(df["signup_date"])
df["last_active_date"] = pd.to_datetime(df["last_active_date"])

# Convert to string instead of Period (fix JSON error)
df["cohort_month"] = df["signup_date"].dt.to_period("M").astype(str)
df["active_month"] = df["last_active_date"].dt.to_period("M").astype(str)

cohort_data = df.groupby(["cohort_month", "active_month"])["user_id"].nunique().reset_index()

cohort_pivot = cohort_data.pivot(
    index="cohort_month",
    columns="active_month",
    values="user_id"
)

cohort_pivot = cohort_pivot.fillna(0)

fig_heat = px.imshow(
    cohort_pivot,
    color_continuous_scale="Blues",
    aspect="auto"
)

fig_heat.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white"
)

st.plotly_chart(fig_heat, use_container_width=True)

   

# =====================================================
# ================= AUTO INSIGHTS =====================
# =====================================================

st.markdown('<div class="section-title">Auto Generated Insights</div>', unsafe_allow_html=True)

ret = retention_rate(df)
churn = churn_rate(df)
premium_rev = rev_sub.get("Premium", 0)

insight_text = f"""
• Current retention rate is {ret}%.
• Churn rate stands at {churn}%.
• Premium subscription contributes ${premium_rev} in revenue.
"""

st.markdown(insight_text)

# =====================================================
# ================= EXPORT PDF ========================
# =====================================================

def generate_pdf():
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("SaaS Product Analytics Report", styles["Title"]))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph(f"Total Users: {len(df)}", styles["Normal"]))
    elements.append(Paragraph(f"Retention Rate: {ret}%", styles["Normal"]))
    elements.append(Paragraph(f"Churn Rate: {churn}%", styles["Normal"]))
    elements.append(Paragraph(f"Total Revenue: ${total_revenue(df)}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("Key Insights:", styles["Heading2"]))
    elements.append(Paragraph(insight_text, styles["Normal"]))

    doc.build(elements)
    buffer.seek(0)
    return buffer

st.markdown('<div class="section-title">Export Report</div>', unsafe_allow_html=True)

pdf_file = generate_pdf()

st.download_button(
    label="Download PDF Report",
    data=pdf_file,
    file_name="saas_product_analytics_report.pdf",
    mime="application/pdf"
)