<<<<<<< HEAD
# streamlit_app.py
# Full-featured Data Cleaning App for Data Analysts
# Run: streamlit run streamlit_app.py

import streamlit as st
import pandas as pd
import numpy as np
from io import StringIO

st.set_page_config(page_title="Data Cleaning App", layout="wide")
st.title("🧹 Data Cleaning Application for Data Analysts")

# -----------------------------
# 1. File Upload
# -----------------------------
st.sidebar.header("1. Upload Data")
file = st.sidebar.file_uploader("Upload CSV / Excel", type=["csv", "xlsx"])

@st.cache_data
def load_data(file):
    if file.name.endswith("csv"):
        return pd.read_csv(file)
    else:
        return pd.read_excel(file)

if file:
    df = load_data(file)
else:
    # Example dataset (used when no file is uploaded)
    data = {
        "Name": ["Alice", "Bob", "Charlie", "Bob", None],
        "Age": [25, np.nan, 35, 35, 40],
        "Salary": [50000, 60000, None, 60000, 70000],
        "Department": ["HR", "IT", "IT", "IT", "Finance"],
        "Join_Date": ["2021-01-01", "2020-06-15", "2019-03-10", "2019-03-10", "2022-08-01"]
    }
    df = pd.DataFrame(data)

# -----------------------------
# 2. Data Overview
# -----------------------------
st.subheader("📊 Data Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", int(df.isna().sum().sum()))

st.dataframe(df, use_container_width=True)

# -----------------------------
# 3. Data Cleaning Options
# -----------------------------
st.sidebar.header("2. Data Cleaning Options")

# A. Remove Duplicates
remove_duplicates = st.sidebar.checkbox("Remove duplicate rows")

# B. Handle Missing Values
missing_option = st.sidebar.selectbox(
    "Handle missing values",
    ["None", "Drop rows", "Fill with mean", "Fill with median", "Fill with mode", "Forward fill", "Backward fill"]
)

# C. Column Selection
columns_to_drop = st.sidebar.multiselect("Drop columns", df.columns.tolist())

# D. Data Type Conversion
st.sidebar.subheader("Data Type Conversion")
dtype_changes = {}
for col in df.columns:
    dtype = st.sidebar.selectbox(
        f"{col}",
        ["No Change", "int", "float", "string", "datetime"],
        key=col
    )
    if dtype != "No Change":
        dtype_changes[col] = dtype

# E. Outlier Treatment (IQR)
handle_outliers = st.sidebar.checkbox("Remove outliers (IQR method)")

# F. Text Cleaning
text_cleaning = st.sidebar.checkbox("Text cleaning (lowercase + trim)")

# -----------------------------
# 4. Apply Cleaning
# -----------------------------
cleaned_df = df.copy()

if remove_duplicates:
    cleaned_df = cleaned_df.drop_duplicates()

if missing_option != "None":
    if missing_option == "Drop rows":
        cleaned_df = cleaned_df.dropna()
    elif missing_option == "Fill with mean":
        cleaned_df = cleaned_df.fillna(cleaned_df.mean(numeric_only=True))
    elif missing_option == "Fill with median":
        cleaned_df = cleaned_df.fillna(cleaned_df.median(numeric_only=True))
    elif missing_option == "Fill with mode":
        cleaned_df = cleaned_df.fillna(cleaned_df.mode().iloc[0])
    elif missing_option == "Forward fill":
        cleaned_df = cleaned_df.fillna(method="ffill")
    elif missing_option == "Backward fill":
        cleaned_df = cleaned_df.fillna(method="bfill")

if columns_to_drop:
    cleaned_df = cleaned_df.drop(columns=columns_to_drop)

for col, dtype in dtype_changes.items():
    try:
        if dtype == "int":
            cleaned_df[col] = cleaned_df[col].astype("Int64")
        elif dtype == "float":
            cleaned_df[col] = cleaned_df[col].astype(float)
        elif dtype == "string":
            cleaned_df[col] = cleaned_df[col].astype(str)
        elif dtype == "datetime":
            cleaned_df[col] = pd.to_datetime(cleaned_df[col], errors="coerce")
    except:
        st.warning(f"Could not convert column {col}")

if handle_outliers:
    numeric_cols = cleaned_df.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        Q1 = cleaned_df[col].quantile(0.25)
        Q3 = cleaned_df[col].quantile(0.75)
        IQR = Q3 - Q1
        cleaned_df = cleaned_df[(cleaned_df[col] >= Q1 - 1.5 * IQR) & (cleaned_df[col] <= Q3 + 1.5 * IQR)]

if text_cleaning:
    text_cols = cleaned_df.select_dtypes(include="object").columns
    for col in text_cols:
        cleaned_df[col] = cleaned_df[col].str.lower().str.strip()

# -----------------------------
# 5. Cleaned Data Output
# -----------------------------
st.subheader("✅ Cleaned Data")
st.dataframe(cleaned_df, use_container_width=True)

# -----------------------------
# 6. Download Cleaned Data
# -----------------------------
csv = cleaned_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download Cleaned CSV",
    csv,
    "cleaned_data.csv",
    "text/csv"
)

# -----------------------------
# End of App
# -----------------------------
=======
# streamlit_app.py
# Full-featured Data Cleaning App for Data Analysts
# Run: streamlit run streamlit_app.py

import streamlit as st
import pandas as pd
import numpy as np
from io import StringIO

st.set_page_config(page_title="Data Cleaning App", layout="wide")
st.title("🧹 Data Cleaning Application for Data Analysts")

# -----------------------------
# 1. File Upload
# -----------------------------
st.sidebar.header("1. Upload Data")
file = st.sidebar.file_uploader("Upload CSV / Excel", type=["csv", "xlsx"])

@st.cache_data
def load_data(file):
    if file.name.endswith("csv"):
        return pd.read_csv(file)
    else:
        return pd.read_excel(file)

if file:
    df = load_data(file)
else:
    # Example dataset (used when no file is uploaded)
    data = {
        "Name": ["Alice", "Bob", "Charlie", "Bob", None],
        "Age": [25, np.nan, 35, 35, 40],
        "Salary": [50000, 60000, None, 60000, 70000],
        "Department": ["HR", "IT", "IT", "IT", "Finance"],
        "Join_Date": ["2021-01-01", "2020-06-15", "2019-03-10", "2019-03-10", "2022-08-01"]
    }
    df = pd.DataFrame(data)

# -----------------------------
# 2. Data Overview
# -----------------------------
st.subheader("📊 Data Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", int(df.isna().sum().sum()))

st.dataframe(df, use_container_width=True)

# -----------------------------
# 3. Data Cleaning Options
# -----------------------------
st.sidebar.header("2. Data Cleaning Options")

# A. Remove Duplicates
remove_duplicates = st.sidebar.checkbox("Remove duplicate rows")

# B. Handle Missing Values
missing_option = st.sidebar.selectbox(
    "Handle missing values",
    ["None", "Drop rows", "Fill with mean", "Fill with median", "Fill with mode", "Forward fill", "Backward fill"]
)

# C. Column Selection
columns_to_drop = st.sidebar.multiselect("Drop columns", df.columns.tolist())

# D. Data Type Conversion
st.sidebar.subheader("Data Type Conversion")
dtype_changes = {}
for col in df.columns:
    dtype = st.sidebar.selectbox(
        f"{col}",
        ["No Change", "int", "float", "string", "datetime"],
        key=col
    )
    if dtype != "No Change":
        dtype_changes[col] = dtype

# E. Outlier Treatment (IQR)
handle_outliers = st.sidebar.checkbox("Remove outliers (IQR method)")

# F. Text Cleaning
text_cleaning = st.sidebar.checkbox("Text cleaning (lowercase + trim)")

# -----------------------------
# 4. Apply Cleaning
# -----------------------------
cleaned_df = df.copy()

if remove_duplicates:
    cleaned_df = cleaned_df.drop_duplicates()

if missing_option != "None":
    if missing_option == "Drop rows":
        cleaned_df = cleaned_df.dropna()
    elif missing_option == "Fill with mean":
        cleaned_df = cleaned_df.fillna(cleaned_df.mean(numeric_only=True))
    elif missing_option == "Fill with median":
        cleaned_df = cleaned_df.fillna(cleaned_df.median(numeric_only=True))
    elif missing_option == "Fill with mode":
        cleaned_df = cleaned_df.fillna(cleaned_df.mode().iloc[0])
    elif missing_option == "Forward fill":
        cleaned_df = cleaned_df.fillna(method="ffill")
    elif missing_option == "Backward fill":
        cleaned_df = cleaned_df.fillna(method="bfill")

if columns_to_drop:
    cleaned_df = cleaned_df.drop(columns=columns_to_drop)

for col, dtype in dtype_changes.items():
    try:
        if dtype == "int":
            cleaned_df[col] = cleaned_df[col].astype("Int64")
        elif dtype == "float":
            cleaned_df[col] = cleaned_df[col].astype(float)
        elif dtype == "string":
            cleaned_df[col] = cleaned_df[col].astype(str)
        elif dtype == "datetime":
            cleaned_df[col] = pd.to_datetime(cleaned_df[col], errors="coerce")
    except:
        st.warning(f"Could not convert column {col}")

if handle_outliers:
    numeric_cols = cleaned_df.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        Q1 = cleaned_df[col].quantile(0.25)
        Q3 = cleaned_df[col].quantile(0.75)
        IQR = Q3 - Q1
        cleaned_df = cleaned_df[(cleaned_df[col] >= Q1 - 1.5 * IQR) & (cleaned_df[col] <= Q3 + 1.5 * IQR)]

if text_cleaning:
    text_cols = cleaned_df.select_dtypes(include="object").columns
    for col in text_cols:
        cleaned_df[col] = cleaned_df[col].str.lower().str.strip()

# -----------------------------
# 5. Cleaned Data Output
# -----------------------------
st.subheader("✅ Cleaned Data")
st.dataframe(cleaned_df, use_container_width=True)

# -----------------------------
# 6. Download Cleaned Data
# -----------------------------
csv = cleaned_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download Cleaned CSV",
    csv,
    "cleaned_data.csv",
    "text/csv"
)

# -----------------------------
# End of App
# -----------------------------
>>>>>>> d2bf6ff793364e7c7c9f2a62a8d9d20485db8aad
