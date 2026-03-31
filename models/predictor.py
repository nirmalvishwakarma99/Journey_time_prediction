import joblib
import pandas as pd

# Load model
model = joblib.load("Random_model.pkl")


def predict_time(distance, stops):
    X = pd.DataFrame([[distance, stops]], columns=['Total_Distance', 'Num_Stops'])
    prediction = model.predict(X)[0]
    return prediction