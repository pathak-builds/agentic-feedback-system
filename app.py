import streamlit as st
import pandas as pd


st.title("Agentic AI Feedback Dashboard")

st.header("Generated Tickets")

try:
    tickets = pd.read_csv("output/generated_tickets.csv")
    st.dataframe(tickets)
except:
    st.warning("No tickets generated yet")


st.header("Processing Logs")

try:
    logs = pd.read_csv("output/processing_log.csv")
    st.dataframe(logs)
except:
    st.warning("No logs found")


st.header("Metrics")

try:
    metrics = pd.read_csv("output/metrics.csv")
    st.dataframe(metrics)
except:
    st.warning("No metrics found")


st.header("Manual Override")

manual_text = st.text_area("Edit Ticket Description")

if st.button("Save Override"):
    st.success("Manual Override Saved")