# data_ingestion.py
import pandas as pd

def ingest_data(file_path: str):
    df = pd.read_csv(file_path)
    # Example preprocessing or storage logic
    df.to_parquet("processed_data.parquet")
    print("Data ingested and saved as Parquet.")

if __name__ == "__main__":
    ingest_data("data/raw_data.csv")
