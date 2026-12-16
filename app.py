import streamlit as st
import pickle
import pandas as pd

st.set_page_config(page_title="House Price Predictor", page_icon="🏠")

@st.cache_resource
def load_model():
    with open("house_price_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

st.title("🏠 House Price Prediction System")
st.write("Enter the details and click Predict.")

med_inc = st.number_input("Median Income (in 10k)", 0.0, 15.0, 3.5)
house_age = st.number_input("House Age", 1, 60, 20)
ave_rooms = st.number_input("Average Rooms", 1.0, 15.0, 5.0)
ave_bedrms = st.number_input("Average Bedrooms", 0.5, 5.0, 1.0)
population = st.number_input("Population", 1, 10000, 1000)
ave_occup = st.number_input("Average Occupancy", 1.0, 10.0, 3.0)
latitude = st.number_input("Latitude", 32.0, 42.0, 34.0)
longitude = st.number_input("Longitude", -125.0, -114.0, -118.0)

if st.button("Predict Price"):
    input_data = pd.DataFrame([{
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude
    }])

    prediction = model.predict(input_data)[0]
    estimated_price = prediction * 100000

    st.success(f"Estimated House Value: ${estimated_price:,.2f}")
    st.caption("Estimate based on the California Housing dataset.")