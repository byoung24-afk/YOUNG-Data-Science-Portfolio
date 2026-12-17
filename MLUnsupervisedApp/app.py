import streamlit as st
import pandas as pd
from sklearn.datasets import load_wine 

st.title("Unsupervised ML Explorer")
st.subheader("Use the sidebar to pick your data and settings, then scroll down to make a prediction!") 
st.sidebar.header("Settings")

#Radio button for user to select dataset
choice = st.sidebar.radio("Choose your dataset:", ["Sample dataset (Wine)", "Upload my own CSV"]) 

if choice == "Upload my own CSV":
    uploaded = st.sidebar.file_uploader("Upload a CSV", type="csv")  # upload box
    if uploaded is None:
        st.stop()             # pause the app until a file arrives
    df = pd.read_csv(uploaded)
else:
    wine = load_wine(as_frame=True)  # use the sample dataset if user didn't upload one
    df = wine.frame.drop(columns=["target"])  # turn the file into a DataFrame
st.dataframe(df.head())  # show the first 5 rows of the dataset

df = df.dropna(axis=1, thresh=len(df) * 0.5) # drop columns with more than 50% missing values
df = df.dropna() # drop missing values

num_cols = df.select_dtypes(include="number").columns.tolist()
features = st.sidebar.multiselect("Choose features", num_cols, default=num_cols[:6])