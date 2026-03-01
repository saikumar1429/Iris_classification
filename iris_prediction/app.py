import streamlit as st
import pickle
import numpy as np

st.title(" Iris Flower Classification App")
model = pickle.load(open("iris_data.pkl", "rb"))

sepal_length = st.number_input("Sepal Length", 0.0, 10.0, )
sepal_width = st.number_input("Sepal Width", 0.0, 10.0, )
petal_length = st.number_input("Petal Length", 0.0, 10.0,)
petal_width = st.number_input("Petal Width", 0.0, 10.0,)
if st.button("Predict"):
    input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction = model.predict(input_data)[0]
    
    species = ["Setosa", "Versicolor", "Virginica"]
    
    st.success(f"Predicted Flower: **{species[prediction]}** ")
