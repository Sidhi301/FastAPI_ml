from fastapi import FastAPI
from pydantic import BaseModel,Field,computed_field
from typing import Optional
import pickle
import pandas as pd 
# import the ml model 
with open("scaler.sav","rb") as f:
    model=pickle.load(f)

app=FastAPI()
#pydantic model to validate the incoming data 
class userInput(BaseModel):
    
