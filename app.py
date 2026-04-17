import streamlit as st

st.set_page_config(page_title="Burnout Predictor", page_icon="🔥")

st.title("🔥 Burnout Predictor App")
st.write("Answer a few questions to check your burnout level.")

# Questions
sleep = st.slider("How many hours do you sleep?", 0, 12, 6)
stress = st.slider("Stress level (1 = low, 10 = high)", 1, 10, 5)
work = st.slider("Work hours per day", 0, 16, 8)
mood = st.slider("Mood level (1 = bad, 10 = good)", 1, 10, 5)

# Prediction logic
if st.button("Check Burnout Level"):
    score = (10 - sleep) + stress + work + (10 - mood)

    if score < 15:
        st.success("✅ Low Burnout — You're doing well!")
    elif score < 25:
        st.warning("⚠️ Moderate Burnout — Take care!")
    else:
        st.error("🔥 High Burnout — You need rest!")
