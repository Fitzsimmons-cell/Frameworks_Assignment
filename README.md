# 📊 CORD-19 Metadata Analysis & Visualization  

This project explores the **CORD-19 research dataset** using **Python data science libraries** and presents findings through an **interactive Streamlit web application**.  

The goal is to practice **real-world data analysis**, **cleaning**, and **visualization**, while also learning to package insights into a simple web app for communication.  

---

## 🎯 Our Objectives  
By completing this project, you will:  
1. Learn how to load and explore large datasets with **pandas**.  
2. Apply basic data cleaning techniques (handling missing values, selecting relevant columns).  
3. Perform summary statistics and group-based analysis.  
4. Create clear and meaningful **visualizations** using **matplotlib** and **seaborn**.  
5. Build a simple **Streamlit application** to present results interactively.  
6. Demonstrate best practices in structuring a Python project and sharing via GitHub.  

---

## 📂 Project Structure  
Frameworks_Assignment/
│
├── make_sample.py # Script: creates a smaller metadata_sample.csv from metadata.csv
├── analysis.py # Script: performs data exploration and visualization
├── app.py # Streamlit app: displays insights interactively
├── metadata.csv # Original Kaggle dataset (too large, not committed to GitHub)
├── metadata_sample.csv # Smaller dataset created for analysis (safe to share)
└── README.md # Project documentation


---

## 📦 Tools & Libraries  
- **Python 3.7+** – main programming language  
- **pandas** – for data loading, cleaning, and analysis  
- **matplotlib** – base plotting library for charts  
- **seaborn** – for advanced, stylish statistical plots  
- **streamlit** – for building an interactive dashboard  

---

## 📊 Dataset Information  
We use the **CORD-19 metadata file** (`metadata.csv`) from the [COVID-19 Open Research Dataset Challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).  

The file contains:  
- Paper titles and abstracts  
- Publication dates  
- Authors and journals  
- Source and metadata information  

⚠️ **Note:** The full file is large (~1GB+). For this project, we create a **sample file** (`metadata_sample.csv`) to make analysis lightweight and beginner-friendly.  

---

## ⚙️ Setup Instructions  

## Clone the repository  
```bash
git clone https://github.com/Fitzsimmonscell/Frameworks_Assignment.git
cd Frameworks_Assignment

2. Install dependencies
pip install pandas matplotlib seaborn streamlit

3. Get the dataset

Download the metadata.csv file from Kaggle CORD-19 Challenge
.

Place it in the project folder.

4. Create a smaller dataset sample
python make_sample.py


This generates metadata_sample.csv with 500 rows for smooth analysis.

## 🔍 Workflow
## Step 1: Data Loading & Cleaning (analysis.py)

Load metadata_sample.csv.

Inspect with .head(), .info(), .describe().

Handle missing values by dropping or filling.

Select useful columns (title, abstract, journal, authors, publish_time).

## Step 2: Data Analysis

Compute statistics like publication counts by year.

Group by journal or year to see trends.

Identify patterns (e.g., surge of publications in 2020).

## Step 3: Visualizations

Line chart → publications per year.

Bar chart → top journals by number of papers.

Histogram → distribution of paper lengths (title or abstract word count).

Scatter plot → relationship between abstract length and year.

All charts include titles, axis labels, and legends.

## Step 4: Streamlit App (app.py)

Run the dashboard with:

streamlit run app.py


Features:

Displays summary statistics.

Shows interactive charts.

Allows filtering by year or journal.

## 🚀 Example Usage

Generate the dataset sample:

python make_sample.py


Run the analysis:

python analysis.py


Launch the app:

streamlit run app.py


Open the app in your browser at http://localhost:8501.

## 📚 Learning Outcomes

By the end of this assignment, you will be confident in:

Using pandas for handling CSV files and cleaning messy data.

Performing basic exploratory data analysis (EDA).

Creating customized visualizations with matplotlib and seaborn.

Building and deploying a Streamlit dashboard.

Sharing reproducible analysis on GitHub.


  ## 🤝 Contribution Guidelines

This project is beginner-friendly. You can:

Extend the analysis with new visualizations.

Add filters or interactive widgets to the Streamlit app.

Share improvements via Pull Requests.

 # You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8502
  Network URL: http://192.168.0.104:8502