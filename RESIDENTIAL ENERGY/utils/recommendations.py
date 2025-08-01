def generate_recommendations(df):
    tips = []
    if df['EnergyConsumption'].max() > 2.0:
        tips.append("⚠ High peak usage detected. Consider shifting heavy appliance use.")
    if (df['anomaly'] == -1).sum() > 2:
        tips.append("⚠ Multiple anomalies found. Check for unusual appliance behavior.")
    if not tips:
        tips.append("✅ Energy usage looks efficient. Good job!")
    return tips