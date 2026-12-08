
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Internship Opportunity Matcher",
    page_icon="🎓",
    layout="wide"
)

# Main heading
st.title("🎓 Internship Opportunity Matcher")

st.write(
    "Find internships that match your skills, interests, and preferences."
)

st.divider()

# Student profile
st.header("👨‍🎓 Student Profile")

student_name = st.text_input("Enter your name")

student_skills = st.text_area(
    "Enter your skills",
    placeholder="Example: Python, Arduino, C, Communication"
)

student_interests = st.text_area(
    "What type of internship are you looking for?",
    placeholder="Example: Embedded Systems, Electronics, IoT"
)

st.divider()

# Internship dataset upload
st.header("📂 Internship Dataset")

uploaded_file = st.file_uploader(
    "Upload your internships.csv file",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        st.success("CSV file uploaded successfully!")

        st.subheader("Internship Data Preview")
        st.dataframe(df, use_container_width=True)

        st.write("Total internships:", len(df))

    except Exception as e:
        st.error(f"Unable to read CSV file: {e}")

else:
    st.info("Please upload your internships.csv file.")

st.divider()

st.caption("AI-powered Internship Opportunity Matcher | Mini Project")

