# app.py

import streamlit as st
from tax_calculator import calculate_old_regime, calculate_new_regime
from plot_utils import plot_tax_comparison
from subsidy_engine import suggest_subsidies

st.title("💰 Smart Tax & Subsidy Prototype")

# User Inputs
income = st.number_input("Enter Annual Income (₹)", min_value=0)
deduction = st.number_input("Enter Total Deductions (₹)", min_value=0)
age = st.number_input("Enter Age", min_value=18, max_value=100)
occupation = st.selectbox("Select Occupation", ["Salaried", "Farmer", "Self-Employed"])

# Tax Calculation
if st.button("Calculate Tax"):

    old_tax = calculate_old_regime(income, deduction)
    new_tax = calculate_new_regime(income)

    st.subheader("📊 Tax Results")

    st.write(f"Old Regime Tax: ₹{old_tax:,.2f}")
    st.write(f"New Regime Tax: ₹{new_tax:,.2f}")

    if old_tax < new_tax:
        st.success("Old Regime is Better ✅")
    elif new_tax < old_tax:
        st.success("New Regime is Better ✅")
    else:
        st.info("Both Regimes Same")

    # Show Graph
    fig = plot_tax_comparison(old_tax, new_tax)
    st.plotly_chart(fig)

# Subsidy Suggestions
if st.button("Check Subsidy Suggestions"):

    schemes = suggest_subsidies(income, age, occupation)

    st.subheader("🏛 Subsidy Suggestions")

    if schemes:
        for scheme in schemes:
            st.write("✅", scheme)
    else:
        st.warning("No major schemes matched based on basic criteria.")