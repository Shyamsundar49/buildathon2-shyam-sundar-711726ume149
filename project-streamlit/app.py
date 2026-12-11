"""
Home Electricity & Bill Estimator (Streamlit)
Buildathon 2 Project

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

Keeps the 7-part structure for tracking daily appliance usage,
calculating kWh units, and estimating monthly electricity cost.
"""
import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(page_title="Home Electricity Estimator", page_icon="⚡")


# ---------- 2. Memory (session_state) ----------
if "appliances" not in st.session_state:
    st.session_state.appliances = []


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("Buildathon 2 — Daily home appliance energy and bill estimator.")
    rate_per_unit = st.number_input(
        "Estimated Tariff per Unit (₹/kWh)",
        min_value=1.0,
        max_value=20.0,
        value=6.0,
        step=0.5,
    )


# ---------- 4. Title ----------
st.title("⚡ Home Electricity & Bill Estimator")
st.caption("Track daily appliance hours to estimate monthly units (kWh) and electricity cost.")


# ---------- 5. Inputs ----------
appliance_defaults = {
    "Ceiling Fan": 75,
    "Refrigerator": 150,
    "Washing Machine": 500,
    "Air Conditioner (1.5 Ton)": 1500,
    "Water Heater (Geyser)": 2000,
    "Television": 100,
    "Mixer Grinder": 750,
    "Custom Appliance": 100,
}

selected_appliance = st.selectbox("Select appliance", list(appliance_defaults.keys()))

if selected_appliance == "Custom Appliance":
    appliance_name = st.text_input("Custom appliance name", value="Desk Lamp")
    watts = st.number_input("Power rating (Watts)", min_value=1, max_value=10000, value=40)
else:
    appliance_name = selected_appliance
    watts = st.number_input(
        "Power rating (Watts)",
        min_value=1,
        max_value=10000,
        value=appliance_defaults[selected_appliance],
    )

hours_per_day = st.slider(
    "Hours used per day",
    min_value=0.0,
    max_value=24.0,
    value=2.0,
    step=0.5,
)


# ---------- 6. Action + logic ----------
if st.button("Add Appliance"):
    if appliance_name.strip() and hours_per_day > 0:
        daily_kwh = round((watts * hours_per_day) / 1000, 3)
        monthly_kwh = round(daily_kwh * 30, 2)
        monthly_cost = round(monthly_kwh * rate_per_unit, 2)

        st.session_state.appliances.append(
            {
                "Appliance": appliance_name.strip(),
                "Watts (W)": watts,
                "Hours/Day": hours_per_day,
                "Daily kWh": daily_kwh,
                "Monthly kWh": monthly_kwh,
                "Est. Monthly Cost (₹)": monthly_cost,
            }
        )
        st.success(f"Added {appliance_name.strip()} ({monthly_kwh} kWh/month)")
    else:
        st.warning("Enter an appliance name and set hours greater than 0.")


# ---------- 7. Output ----------
st.subheader("Usage Summary & Breakdown")
if st.session_state.appliances:
    total_daily_kwh = round(sum(item["Daily kWh"] for item in st.session_state.appliances), 2)
    total_monthly_kwh = round(sum(item["Monthly kWh"] for item in st.session_state.appliances), 2)
    total_monthly_cost = round(sum(item["Est. Monthly Cost (₹)"] for item in st.session_state.appliances), 2)

    col1, col2, col3 = st.columns(3)
    col1.metric("Daily Usage", f"{total_daily_kwh} kWh")
    col2.metric("Est. Monthly Units", f"{total_monthly_kwh} kWh")
    col3.metric("Est. Monthly Bill", f"₹{total_monthly_cost}")

    st.table(st.session_state.appliances)

    chart_data = {
        item["Appliance"]: item["Monthly kWh"]
        for item in st.session_state.appliances
    }
    st.bar_chart(chart_data)
else:
    st.info("No appliances added yet. Select an appliance and click Add Appliance above.")
