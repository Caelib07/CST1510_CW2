# Question: Which category has the highest average value, and how do the top categories compare?

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
  st.info(
      "The database is empty. Run `python load_data.py` in the terminal first."
  )
  st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(
    f"Show these {category} values", choices, default=choices
)
df = df[df[category].isin(chosen)].dropna(subset=[value])

# exercise filter: limit to top N categories by average value
if not df.empty:
  max_cats = max(1, df[category].nunique())
  top_n = st.sidebar.slider(
      f"Top N {category} by average {value}", 1, max_cats, min(10, max_cats)
  )
  top_categories = (
      df.groupby(category)[value].mean().nlargest(top_n).index
  )
  df = df[df[category].isin(top_categories)]

if df.empty:
  st.warning("No rows match these filters.")
  st.stop()

# exercise calculation: category with highest average
avg_by_cat = df.groupby(category)[value].mean()
top_cat = avg_by_cat.idxmax()
top_cat_avg = round(avg_by_cat.max(), 2)

# headline numbers (4 columns to answer the exercise question)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())
c4.metric(f"Top {category} (Avg)", f"{top_cat} ({top_cat_avg})")

# charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(avg_by_cat.sort_values(ascending=False))

# exercise chart: total sum per category
st.subheader(f"Total {value} by {category}")
st.area_chart(df.groupby(category)[value].sum().sort_values(ascending=False))

st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))