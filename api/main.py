from fastapi import FastAPI
from pydantic import BaseModel,Field 


app = FastAPI()

class Car(BaseModel):
    year : int = Field(ge=0)
    make : str
    model : str
    mileage : int = Field(ge=0)

@app.post("/predict")
def predict_price(car: Car):
    return{"predicted_price": 20000}