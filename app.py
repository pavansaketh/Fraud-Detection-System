import numpy as np
import tensorflow as tf
import streamlit as st

@st.cache_resource
def load_model():
    model = tf.keras.models.load_model("tnn_fraud_detection_model.keras", compile=False)
    return model

model = load_model()

st.title("TNN Fraud Detection Prediction App")

st.write("Enter input values and get prediction from your trained TNN model.")


st.subheader("Input Features")


f1 = st.number_input("Feature 1", value=0.0)
f2 = st.number_input("Feature 2", value=0.0)
f3 = st.number_input("Feature 3", value=0.0)
f4 = st.number_input("Feature 4", value=0.0)
f5 = st.number_input("Feature 5", value=0.0)
f6 = st.number_input("Feature 6", value=0.0)
f7 = st.number_input("Feature 7", value=0.0)
f8 = st.number_input("Feature 8", value=0.0)
f9 = st.number_input("Feature 9", value=0.0)
f10 = st.number_input("Feature 10", value=0.0)
f11 = st.number_input("Feature 11", value=0.0)
f12 = st.number_input("Feature 12", value=0.0)
f13 = st.number_input("Feature 13", value=0.0)
f14 = st.number_input("Feature 14", value=0.0)
f15 = st.number_input("Feature 15", value=0.0)
f16 = st.number_input("Feature 16", value=0.0)
f17 = st.number_input("Feature 17", value=0.0)
f18 = st.number_input("Feature 18", value=0.0)
f19 = st.number_input("Feature 19", value=0.0)
f20 = st.number_input("Feature 20", value=0.0)
f21 = st.number_input("Feature 21", value=0.0)
f22 = st.number_input("Feature 22", value=0.0)
f23 = st.number_input("Feature 23", value=0.0)
f24 = st.number_input("Feature 24", value=0.0)
f25 = st.number_input("Feature 25", value=0.0)
f26 = st.number_input("Feature 26", value=0.0)
f27 = st.number_input("Feature 27", value=0.0)
f28 = st.number_input("Feature 28", value=0.0)

if st.button("Predict"):
    input_data = np.array([[f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22, f23, f24, f25, f26, f27, f28]], dtype=np.float32)


    prediction = model.predict(input_data)

    st.subheader("Model Output")
    st.write(prediction)

    prob = float(prediction[0][0])
    st.write(f"Probability of class 1: {prob:.4f}")
    if prob > 0.5:
        st.write("Predicted class: Genuine")
    else:
        st.write("Predicted class: Fraud")