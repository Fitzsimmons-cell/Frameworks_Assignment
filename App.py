# Streamlit web application for CORD-19 exploration

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title(" CORD-19 Research Papers Explorer")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_sample.csv")
    df = df.drop_duplicates(subset="cord_uid")
    df = df.dropna(subset=["title", "abstract", "publish_time"])
    df["year"] = pd.to_datetime(df["publish_time"], errors="coerce").dt.year
    df["abstract_length"] = df["abstract"].str.split().apply(len)
    return df

df = load_data()

# Dataset Preview
st.subheader("Dataset Preview")
if st.checkbox("Show raw data"):
    st.write(df.head(20))

# Publications per year
st.subheader("Publications per Year")
df_year = df.dropna(subset=["year"]).copy()
df_year["year"] = df_year["year"].astype(int)
pubs_per_year = df_year["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(pubs_per_year.index, pubs_per_year.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
ax.set_xticks(pubs_per_year.index)  # Set ticks at integer years
ax.set_xticklabels([str(year) for year in pubs_per_year.index], rotation=45)  # Format as int
st.pyplot(fig)

# Top journals
st.subheader("Top 10 Journals")
top_journals = df["journal"].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
st.pyplot(fig)

# Abstract length distribution
st.subheader("Abstract Length Distribution")
fig, ax = plt.subplots()
sns.histplot(df["abstract_length"], bins=30, kde=True, ax=ax)
st.pyplot(fig)

# Scatter plot
st.subheader("Abstract Length vs Year")
fig, ax = plt.subplots()
sns.scatterplot(x="year", y="abstract_length", data=df, alpha=0.5, ax=ax)
st.pyplot(fig)
