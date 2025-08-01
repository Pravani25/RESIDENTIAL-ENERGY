import streamlit as st
import pandas as pd
import altair as alt

st.title("Energy App")

# Sidebar menu
option = st.sidebar.selectbox("Choose an option", ["Dashboard", "Chatbot"])

if option == "Dashboard":
    st.header("📊 Energy Consumption Dashboard")

    uploaded_file = st.file_uploader("Upload your energy CSV file", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])

        # 1. Energy Consumption Distribution
        st.subheader("📊 Energy Consumption Distribution")
        hist = alt.Chart(df).mark_bar().encode(
            alt.X("EnergyConsumption", bin=alt.Bin(maxbins=30)),
            y='count()',
        ).properties(width=700)
        st.altair_chart(hist)

        # 2. Daily Energy Consumption
        df['date'] = df['Timestamp'].dt.date
        daily_consumption = df.groupby('date')['EnergyConsumption'].sum().reset_index()
        st.subheader("📅 Daily Energy Consumption")
        st.line_chart(daily_consumption.set_index('date')['EnergyConsumption'])

        # 3. Average Hourly Energy Consumption
        df['hour'] = df['Timestamp'].dt.hour
        hourly_avg = df.groupby('hour')['EnergyConsumption'].mean().reset_index()
        st.subheader("⏰ Average Hourly Energy Consumption")
        st.bar_chart(hourly_avg.set_index('hour')['EnergyConsumption'])

        # 4. Daily Anomaly Count
        if 'anomaly' in df.columns:
            anomalies = df[df['anomaly'] == -1]
            anomalies_count = anomalies.groupby('date').size().reset_index(name='anomaly_count')
            st.subheader("⚠️ Daily Anomaly Count")
            st.bar_chart(anomalies_count.set_index('date')['anomaly_count'])
        else:
            st.write("⚠️ No 'anomaly' column found in data.")

        # 5. Forecast Error Over Time
        if 'forecast_kwh' in df.columns:
            df['forecast_error'] = (df['EnergyConsumption'] - df['forecast_kwh']).abs()
            st.subheader("📉 Forecast Error Over Time")
            st.line_chart(df.set_index('Timestamp')['forecast_error'])
        else:
            st.write("⚠️ No 'forecast_kwh' column found in data.")

        # Download button
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Processed Data as CSV",
            data=csv,
            file_name='processed_energy_data.csv',
            mime='text/csv'
        )
    else:
        st.write("Please upload a CSV file to display the analytics.")

elif option == "Chatbot":
    st.header("🤖 Chatbot")
    st.write("This is a placeholder for chatbot functionality.")
    user_input = st.text_input("You:", "")
    if user_input:
        # Here you would add chatbot response logic
        st.write(f"Chatbot response to: {user_input}")
