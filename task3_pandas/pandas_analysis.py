"""
Task 3: Data Analysis with Pandas
Alfido Tech - Python Developer Internship

Dataset: superstore_sample.csv (Superstore-style retail sales data)
Columns: Order ID, Category, Sub-Category, Region, Segment,
         Sales, Quantity, Discount, Profit

What this script does:
1. Loads and inspects the CSV dataset
2. Cleans missing / incorrect data
3. Applies filtering, grouping, and aggregation
4. Prints plain-English insights at the end

Run it with:  python pandas_analysis.py
(If using your own dataset, swap the CSV filename in load_data()
 and adjust column names to match your file.)
"""

import pandas as pd
import os

# Always look for the CSV in the same folder as this script,
# no matter where the script is run from (fixes "FileNotFoundError"
# when running from a different working directory in VS Code).
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(SCRIPT_DIR, "superstore_sample.csv")


# ------------------------------------------------------------------
# 1. LOAD & INSPECT
# ------------------------------------------------------------------
def load_data(path=FILE_NAME):
    df = pd.read_csv(path)
    print(f"[OK] Loaded '{path}' -> {df.shape[0]} rows, {df.shape[1]} columns\n")

    print("--- First 5 rows ---")
    print(df.head(), "\n")

    print("--- Column info ---")
    print(df.info(), "\n")

    print("--- Missing values per column ---")
    print(df.isnull().sum(), "\n")

    print("--- Duplicate rows ---")
    print(f"{df.duplicated().sum()} duplicate row(s) found\n")

    return df


# ------------------------------------------------------------------
# 2. CLEAN THE DATA
# ------------------------------------------------------------------
def clean_data(df):
    df = df.copy()

    # a) Remove exact duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    print(f"[CLEAN] Removed {before - len(df)} duplicate row(s)")

    # b) Missing 'Sales' -> fill with the median sales value (robust to outliers)
    median_sales = df["Sales"].median()
    missing_sales = df["Sales"].isnull().sum()
    df["Sales"] = df["Sales"].fillna(median_sales)
    print(f"[CLEAN] Filled {missing_sales} missing 'Sales' value(s) with median ({median_sales:.2f})")

    # c) Missing 'Region' -> fill with 'Unknown' rather than dropping the row
    missing_region = df["Region"].isnull().sum()
    df["Region"] = df["Region"].fillna("Unknown")
    print(f"[CLEAN] Filled {missing_region} missing 'Region' value(s) with 'Unknown'")

    # d) Invalid 'Quantity' (negative numbers don't make sense) -> drop those rows
    bad_qty = (df["Quantity"] < 0).sum()
    df = df[df["Quantity"] >= 0]
    print(f"[CLEAN] Dropped {bad_qty} row(s) with negative Quantity")

    print(f"[CLEAN] Final clean dataset: {df.shape[0]} rows\n")
    return df


# ------------------------------------------------------------------
# 3. FILTER, GROUP, AGGREGATE
# ------------------------------------------------------------------
def analyze(df):
    print("=== High-value orders (Sales > 1000) ===")
    high_value = df[df["Sales"] > 1000]
    print(f"{len(high_value)} orders above 1000 in sales\n")

    print("=== Total Sales & Profit by Category ===")
    by_category = df.groupby("Category")[["Sales", "Profit"]].sum().round(2)
    print(by_category, "\n")

    print("=== Average Profit Margin by Region ===")
    df["Profit Margin %"] = (df["Profit"] / df["Sales"] * 100).round(2)
    by_region = df.groupby("Region")["Profit Margin %"].mean().round(2)
    print(by_region, "\n")

    print("=== Top 5 Sub-Categories by Total Sales ===")
    top_subcats = (
        df.groupby("Sub-Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .round(2)
    )
    print(top_subcats, "\n")

    print("=== Orders per Segment ===")
    print(df["Segment"].value_counts(), "\n")

    return {
        "by_category": by_category,
        "by_region": by_region,
        "top_subcats": top_subcats,
    }


# ------------------------------------------------------------------
# 4. PLAIN-ENGLISH INSIGHTS
# ------------------------------------------------------------------
def print_insights(results):
    by_category = results["by_category"]
    by_region = results["by_region"]
    top_subcats = results["top_subcats"]

    best_category = by_category["Profit"].idxmax()
    worst_category = by_category["Profit"].idxmin()
    # exclude "Unknown" (rows with missing region) from the "best region" insight
    known_regions = by_region.drop("Unknown", errors="ignore")
    best_region = known_regions.idxmax()
    top_subcat = top_subcats.idxmax()

    print("=== INSIGHT SUMMARY (plain words) ===")
    print(f"1. '{best_category}' is the most profitable category overall.")
    print(f"2. '{worst_category}' has the lowest profit among all categories - worth investigating discounts here.")
    print(f"3. The '{best_region}' region has the best average profit margin, meaning orders there are the most efficient.")
    print(f"4. '{top_subcat}' is the best-selling sub-category by total sales value.")
    print(f"5. After cleaning, the dataset is free of duplicate orders and invalid (negative) quantities,")
    print(f"   so these numbers reflect realistic, trustworthy data.")


# ------------------------------------------------------------------
# MAIN
# ------------------------------------------------------------------
def main():
    df = load_data()
    df_clean = clean_data(df)
    results = analyze(df_clean)
    print_insights(results)


if __name__ == "__main__":
    main()
