import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

def main():
    st.title("Data Analysis")
    st.sidebar.title("Upload Your Data")
    
    upload_file = st.sidebar.file_uploader("Choose your file", type=["csv", "xlsx", "json", "txt", "xml"])
    if upload_file is not None:
        try:
            if upload_file.name.endswith('.csv'):
                data = pd.read_csv(upload_file)
            elif upload_file.name.endswith('.xlsx'):
                data = pd.read_excel(upload_file)
            elif upload_file.name.endswith('.json'):
                data = pd.read_json(upload_file)
            elif upload_file.name.endswith('.txt'):
                data = pd.read_csv(upload_file, delimiter='\t')
            elif upload_file.name.endswith('.xml'):
                data = pd.read_xml(upload_file)
            else:
                st.error("Unsupported file format!")
                return
            
            st.sidebar.success("File uploaded successfully!")
            
            st.subheader("Data Preview")
            st.dataframe(data.head())
            st.subheader("Data Summary")
            st.write("Shape of data is ", data.shape)
            st.write("columns in data are ", data.columns)
            st.write("missing values in data are ", data.isnull().sum())
            st.subheader("Data Statistics")
            st.write(data.describe())
            st.subheader("Data Visualization")
            numeric_cols = data.select_dtypes(include=np.number).columns
            if len(numeric_cols) > 0:
                st.write("Correlation Heatmap")
                plt.figure(figsize=(10, 6))
                sns.heatmap(data[numeric_cols].corr(), annot=True, cmap='coolwarm')
                st.pyplot(plt)
            else:
                st.write("No numeric columns to visualize.")
                
            st.subheader("Data Insights")
            st.write("Here you can add insights based on your data analysis.")
            st.write("For example, you can identify trends, patterns, or anomalies in the data.")
            st.write("You can also provide recommendations based on the insights you have gathered.")
            st.text_area("Add your insights here...")
            st.text_area("Add your recommendations here...")
            
             
        except Exception as e:
            st.error(f"Error loading file: {e}")
            
            
if __name__ == "__main__":
    main()