from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# 1. Initialize the FastAPI app
app = FastAPI(title="Iris Classification API")

# 2. Load the trained model
# We load it when the app starts so it's ready for predictions
model = joblib.load("iris_model.pkl")

# 3. Define the data structure for incoming requests
class IrisData(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# Endpoint 1: A simple root endpoint to check if the API is running
@app.get("/")
def read_root():
    return {"message": "Welcome to the Iris Classification API! The server is running smoothly."}

# Endpoint 2: The prediction endpoint
@app.post("/predict")
def predict_species(data: IrisData):
    # Convert the incoming JSON data into a numpy array for the model
    features = np.array([[
        data.sepal_length, 
        data.sepal_width, 
        data.petal_length, 
        data.petal_width
    ]])
    
    # Make the prediction
    prediction = model.predict(features)
    
    # The target names mapping (0: setosa, 1: versicolor, 2: virginica)
    species_mapping = {0: "setosa", 1: "versicolor", 2: "virginica"}
    predicted_species = species_mapping[prediction[0]]
    
    return {
        "prediction": int(prediction[0]),
        "species": predicted_species
    }