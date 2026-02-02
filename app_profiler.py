import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Title of the app
st.title("Professional Profile of Dumisani Zambukere")

# Collect basic information
name = "Dumisani Zambukere"
field = "Metallurgical Engineer"
institution = "University of the Witwatersrand"

# Display basic profile information
st.header("Professional Overview")
col1, col2 = st.columns([1,2])
with col1: st.image("https://lionandsafaripark.com/wp-content/uploads/2025/05/What-Makes-the-South-African-Lion-So-Special-1.jpeg")

with col2:
    name = "Mr. Dumisani Zambukere"
    field = "MSc(Chemical Engineering)"
    institution = "University of the Witwatersrand"
    
    st.write(f"**{name}**")
    st.write(f"**Field:** {field}")
    st.write(f"**Institution:** {institution}")
    
# Plot for the best performing models for ethanol concentration
st.header("Research Findings")

# Add a section for publications
st.header("Publications")
uploaded_file = st.file_uploader("Upload a CSV of Publications", type="csv")

if uploaded_file:
    publications = pd.read_csv(uploaded_file)
    st.dataframe(publications)

    # Add filtering for year or keyword
    keyword = st.text_input("Filter by keyword", "")
    if keyword:
        filtered = publications[
            publications.apply(lambda row: keyword.lower() in row.astype(str).str.lower().values, axis=1)
        ]
        st.write(f"Filtered Results for '{keyword}':")
        st.dataframe(filtered)
    else:
        st.write("Showing all publications")

# Add a section for visualizing publication trends
st.header("Publication Trends")
if uploaded_file:
    if "Year" in publications.columns:
        year_counts = publications["Year"].value_counts().sort_index()
        st.bar_chart(year_counts)
    else:
        st.write("The CSV does not have a 'Year' column to visualize trends.")

# Add STEM Data Section
st.header("Explore Ethanol Prediction results")

# Generate dummy data
ethanol_data = pd.DataFrame({
    "Model": ["Adaptive Boosting", "Decision Trees", "Gradient Boosting", "Random Forest", "Extreme Randomized Trees"],
    "Coefficient_of_determination(R2)": [0.995, 0.987, 0.973, 0.922, 0.605],
    "RMSE": [21.22, 21.18, 23.15, 20.98, 25.44]
})


# Tabbed view for STEM data
st.subheader("Ethanol Data Viewer")
data_option = st.selectbox(
    "Choose a dataset to explore", 
    ["Ethanol Production Experiments"]
)

if data_option == "Ethanol Production Experiments":
    st.write("### Ethanol Prediction Data")
    st.dataframe(ethanol_data)

    # Add widget to filter by Energy levels
    R2_filter = st.slider("Filter by Coefficient of determination (R2)", 0.0, 1.0, (0.0, 1.0))
    filtered_ethanol = ethanol_data[
        ethanol_data["Coefficient_of_determination(R2)"].between(R2_filter[0], R2_filter[1])
    ]
    st.write(f"Filtered Results for Ethanol Range {R2_filter}:")
    st.dataframe(filtered_ethanol)


# Add experience section
st.header("Experience")
col1, col2 = st.columns([1,2])
with col1: st.image("https://doerun.com/wp-content/uploads/2018/09/Doe-Run_Milling-Career_SEMO-Buick-Mill-flotation_5D3_2745.jpg")

with col2:
    role = "Metallurgical Engineering Intern"
    company = "Palabora Mining Company"
    duration = "Jul 2024 - Current"
    
    st.subheader(f"**{role}**")
    st.write(f"**Company:** {company}")
    st.write(f"**Duration:** {duration}")



# Add a contact section

st.header("Contact Information")
    #Details of contact information
email = "dlzambu@gmail.com"
linkedin = "Dumisani Zambukere"
st.write(f"**Email**: {email}.")
st.write(f"**Linkedin**: {linkedin}")