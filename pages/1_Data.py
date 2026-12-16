import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_database()

try:
  df = get_all_records(conn)
except Exception:  # the records table does not exist yet
  st.info(
      "The database has no data yet. Run `python load_data.py` in the terminal"
      " first."
  )
  st.stop()

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
  df = search_records(conn, search_column, search_text)

# exercise: filter numeric column above a chosen minimum value
numeric_cols = [
    c for c in df.select_dtypes(include="number").columns if c != "id"
]
if numeric_cols and not df.empty:
  f_left, f_right = st.columns([1, 2])
  filter_col = f_left.selectbox("Filter numeric column", numeric_cols)
  col_min = float(df[filter_col].min())
  col_max = float(df[filter_col].max())
  if col_min < col_max:
    min_val = f_right.slider(
        f"Minimum {filter_col}",
        min_value=col_min,
        max_value=col_max,
        value=col_min,
    )
    df = df[df[filter_col] >= min_val]

# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)
conn.close()