import joblib
import streamlit as st
import pandas as pd
import time



grading = [
    {
        "score": 35,
        "color": "#FF4B4B",  # Red
        "label": "Fail",
    },
    {
        "score": 50,
        "color": "#FFA500",  # Orange
        "label": "Pass",
    },
    {
        "score": 75,
        "color": "#FFD700",  # Gold
        "label": "Good",
    },
    {
        "score": 100,
        "color": "#32CD32",  # Lime Green
        "label": "Excellent",
    }
]






# Load model
model = joblib.load("student_performance_model.pkl")

# App title
st.title("🎓 Student Performance Predictor")
st.write("Fill in the student details to predict their total performance score.")

# Collect user input
Gender = st.selectbox("Gender", ["Male", "Female"]) 
Age = st.number_input("Age", min_value=10, max_value=100, step=1)
Department = st.selectbox("Department", ["Mathematics", "Business", "CS", "Engineering"])
Study_Hours_per_Week = st.number_input("Study Hours per Week", min_value=0, max_value=100)
Extracurricular_Activities = st.selectbox("Extracurricular Activities", ["Yes", "No"])
Projects_Score = st.number_input("Projects Score", min_value=0, max_value=100)
Final_Score = st.number_input("Final Exam Score", min_value=0, max_value=100)
Assignments_Avg = st.number_input("Assignments Average", min_value=0, max_value=100)
Attendance = st.number_input("Attendance (%)", min_value=0, max_value=100)

# Prediction button
if st.button("🔮 Predict Total Score", use_container_width=True):
    with st.spinner("Analyzing student performance..."):
        import time
        time.sleep(2)

    input_data = pd.DataFrame([{
        "Age": Age,
        "Gender": Gender,
        "Department": Department,
        "Study_Hours_per_Week": Study_Hours_per_Week,  
        "Extracurricular_Activities": Extracurricular_Activities,
        "Projects_Score": Projects_Score,
        "Final_Score": Final_Score,
        "Assignments_Avg": Assignments_Avg,
        "Attendance (%)": Attendance
    }])

    # Make prediction
    prediction = model.predict(input_data)[0]

    # bar animation
    progress_placeholder = st.empty()
    progress = progress_placeholder.progress(0)
    for i in range(int(prediction)):
        progress.progress(i + 1)
        time.sleep(0.01)
    time.sleep(0.3)
    progress_placeholder.empty()

    for grade in grading:
        if prediction <= grade["score"]:
            st.markdown(
                f"<h3 style='color:{grade['color']};text-align:center;'>"
                f"Predicted Score: {prediction:.2f} ({grade['label']})"
                f"</h3>",
                unsafe_allow_html=True
            )
            break
    