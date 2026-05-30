import pandas as pd

def create_rfm(df):

    df['Recency'] = 100 - df['SpendingScore']
    df['Frequency'] = df['Age'] // 5
    df['Monetary'] = df['AnnualIncomeINR']

    rfm = df[['CustomerName', 'Recency', 'Frequency', 'Monetary']]

    return rfm