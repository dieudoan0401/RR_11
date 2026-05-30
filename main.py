import pandas as pd
import seaborn as sns


def main():
    df = sns.load_dataset("tips")

    print("Reproducible UV Project")
    print("-" * 40)

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nSummary statistics:")
    print(df.describe())

    print("\nAverage total bill by day:")
    avg_total_bill = df.groupby("day")["total_bill"].mean().round(2)
    print(avg_total_bill)

    print("\nAverage tip by smoker status:")
    avg_tip_by_smoker = df.groupby("smoker")["tip"].mean().round(2)
    print(avg_tip_by_smoker)


if __name__ == "__main__":
    main()