from fastapi import FastAPI
import pandas as pd
from fastapi.responses import JSONResponse
from Model.predict import predict_output, Model_Version, model
from schema.prediction_response import PredictionResponse

from schema.user_input import UserInput
import warnings
warnings.filterwarnings("ignore")


app = FastAPI()

# home route endpoint for human readable message  
@app.get("/")
def Home():
    return {"message": "Welcome to the Insurance Premium Prediction API"}



# health check endpoint for monitoring the api status for machine readability
@app.get("/health")
def health_check():
    return {"status": "API is healthy ok", "model_version": Model_Version,'model_loaded': model is not None}

 
# creating the prediction endpoint
@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    try:
        prediction = predict_output(user_input)

        return PredictionResponse(
            predicted_category=prediction["predicted_category"],
            confidence=prediction["confidence"],
            class_probabilities=prediction["class_probabilities"]
        )

    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})



# run this app with: uvicorn app:app --reload
