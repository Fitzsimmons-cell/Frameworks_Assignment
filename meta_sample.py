import pandas as pd

# Adjust this path if your metadata.csv is located elsewhere
full_path = "metadata.csv"

try:
    print("Loading metadata file (full)...")
    df_full = pd.read_csv(full_path, low_memory=False)
    print("Full file loaded. Number of rows:", len(df_full))
    
    # Take a random sample of 1000 rows
    df_sample = df_full.sample(n=1000, random_state=42)
    
    # Save to a sample file
    sample_filename = "metadata_sample.csv"
    df_sample.to_csv(sample_filename, index=False)
    print(f" Sample file saved as {sample_filename}, shape:", df_sample.shape)
    
except FileNotFoundError:
    print(f" Could not find file: {full_path}. Make sure metadata.csv is in your project folder.")
except Exception as e:
    print(" An error occurred:", str(e))
