import streamlit as st

# Title
st.title("💰 Simple Interest Calculator")

# User Inputs
principal = st.number_input("Enter the Principal Amount:", min_value=0.0, format="%.2f")
rate = st.number_input("Enter the Rate of Interest (%):", min_value=0.0, format="%.2f")
year = st.number_input("Enter Time in Years:", min_value=0, step=1)
month = st.number_input("Enter Time in Months:", min_value=0, max_value=11, step=1)

# Button to calculate
if st.button("Calculate"):
    time = year + (month / 12)
    interest = (principal * rate * time) / 100
    maturity_amount = principal + interest

    st.success(f"Interest Amount: ₹{interest:.2f}")
    st.success(f"Maturity Amount: ₹{maturity_amount:.2f}")