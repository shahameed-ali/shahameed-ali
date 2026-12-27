"""Streamlit demo interface for quick-commerce forecasting system."""

import streamlit as st


def main():
    """Main Streamlit application."""
    st.title("Quick-Commerce Demand Forecasting Dashboard")
    
    # Sidebar
    with st.sidebar:
        forecast_model = st.selectbox(
            "Forecast Model",
            options=["Prophet", "XGBoost"]
        )
        horizon = st.slider("Prediction Horizon (days)", 7, 90, 30)
    
    # Main content
    st.header("Demand Forecasting Results")
    st.write("Select parameters and view forecasts below...")


if __name__ == "__main__":
    main()
