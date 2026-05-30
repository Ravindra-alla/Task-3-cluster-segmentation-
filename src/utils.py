import os
import pandas as pd

def create_folders():

    folders = [
        "outputs/charts",
        "outputs/reports",
        "outputs/models"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    print("Folders created successfully!")

def show_basic_info(df):

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns)

def save_clustered_data(df):

    df.to_csv(
        "outputs/reports/clustered_customers.csv",
        index=False
    )

    print("\nClustered data saved!")