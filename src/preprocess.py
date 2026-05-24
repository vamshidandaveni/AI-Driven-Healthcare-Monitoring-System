import numpy as np
from sklearn.preprocessing import MinMaxScaler

def preprocess_data(df):
    features = df[[
        "heart_rate",
        "spo2",
        "steps",
        "sleep_hours"
    ]]

    scaler = MinMaxScaler()
    scaled = scaler.fit_transform(features)

    return scaled
