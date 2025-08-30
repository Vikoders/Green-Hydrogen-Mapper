from src.utils import greet

if __name__ == "__main__":
    print("Running Green Hydrogen Mapper...")
    greet("Anuj")


 
import streamlit as st
import pandas as pd

# Title of the app
st.title("🌱 Green Hydrogen Mapper")

# Intro text
st.write("Welcome to the Green Hydrogen Mapper Hackathon Project! 🚀")
st.write("Upload your renewable energy dataset (CSV) to explore hydrogen production potential.")

# File uploader
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

# If user uploads a file
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File uploaded successfully!")
    
    # Show preview of data
    st.write("Here’s a quick look at your dataset:")
    st.dataframe(df.head())
