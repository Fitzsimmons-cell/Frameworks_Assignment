# Exploratory Data Analysis on CORD-19 metadata sample

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
print(" Loading dataset...")
df = pd.read_csv("metadata_sample.csv")
print(" Dataset loaded! Rows:", len(df))
print(df.head())

# Explore dataset
print("\n=== Dataset Info ===")
print(df.info())
print("\nMissing values per column:\n", df.isnull().sum())

# Clean dataset
df = df.drop_duplicates(subset="cord_uid")
df = df.dropna(subset=["title", "abstract", "publish_time"])
df["year"] = pd.to_datetime(df["publish_time"], errors="coerce").dt.year
df["abstract_length"] = df["abstract"].str.split().apply(len)

# Visualization 1: Publications per year
pubs_per_year = df["year"].value_counts().sort_index()
plt.figure(figsize=(8,5))
sns.barplot(x=pubs_per_year.index, y=pubs_per_year.values)
plt.title("Publications per Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# Visualization 2: Top 10 journals
top_journals = df["journal"].value_counts().head(10)
plt.figure(figsize=(8,5))
sns.barplot(y=top_journals.index, x=top_journals.values)
plt.title("Top 10 Journals")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.show()

# Visualization 3: Abstract length distribution
plt.figure(figsize=(8,5))
sns.histplot(df["abstract_length"], bins=30, kde=True)
plt.title("Distribution of Abstract Lengths")
plt.xlabel("Number of Words")
plt.ylabel("Frequency")
plt.show()

# Visualization 4: Scatter plot
plt.figure(figsize=(8,5))
sns.scatterplot(x="year", y="abstract_length", data=df, alpha=0.5)
plt.title("Abstract Length vs Year")
plt.xlabel("Year")
plt.ylabel("Abstract Length (words)")
plt.show()
