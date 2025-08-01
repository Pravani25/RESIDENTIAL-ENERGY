import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

df = pd.read_csv("data/sample_energy.csv")
df['timestamp'] = pd.to_datetime(df['Timestamp'])
df['hour'] = df['timestamp'].dt.hour

X = df[['hour', 'Temperature']]
y = df['EnergyConsumption']

model = RandomForestRegressor()
model.fit(X, y)
joblib.dump(model, "models/forecast_model.pkl")