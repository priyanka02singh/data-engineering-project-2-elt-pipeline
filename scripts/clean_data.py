import pandas as pd

def clean():
    # Load raw data
    df = pd.read_csv("data/raw_data.csv")

    # Handle missing values (if any) 
    df = df.dropna()

    # Rename columns (good practice)
    df.columns = [col.lower() for col in df.columns]

    # Save cleaned data
    df.to_csv("data/clean_data.csv", index=False)

if __name__ == "__main__":
    clean()
