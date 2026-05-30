import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data(path):
    df = pd.read_csv(path)
    return df

def preprocess_data(df):

    # Selecting important features
    features = df[['Age', 'AnnualIncomeINR', 'SpendingScore']]

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(features)

    return scaled_data