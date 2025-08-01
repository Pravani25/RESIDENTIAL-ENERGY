import pandas as pd

def preprocess(df):
    df['timestamp'] = pd.to_datetime(df['Timestamp'])
    df['hour'] = df['timestamp'].dt.hour
    return df[['hour', 'Temperature']]