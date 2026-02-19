import pandas as pd
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def clean_data(df):
    logging.info("Cleaning data...")
    
    # Remove empty rows
    df = df.dropna(how="all")

    # Strip spaces from column names
    df.columns = df.columns.str.strip()

    # Standardize column names
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    # Convert date column
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Remove rows with invalid dates
    df = df.dropna(subset=["date"]) if "date" in df.columns else df

    return df

def generate_summary(df):
    logging.info("Generating summary...")

    if "category" in df.columns and "amount" in df.columns:
        summary = df.groupby("category")["amount"].sum().reset_index()
        return summary
    else:
        raise ValueError("Required columns not found.")

def main():
    try:
        logging.info("Process started.")

        df = pd.read_csv("input.csv")
        df = clean_data(df)
        summary = generate_summary(df)

        with pd.ExcelWriter("output.xlsx") as writer:
            df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
            summary.to_excel(writer, sheet_name="Summary", index=False)

        logging.info("Process completed successfully.")

    except Exception as e:
        logging.error(f"Error: {e}")
        print("An error occurred. Check automation.log")

if __name__ == "__main__":
    main()
