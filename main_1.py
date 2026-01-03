from fastapi import FastAPI,Path ,HTTPException,Query,status
from pydantic import BaseModel,EmailStr,AnyUrl,Field,computed_field
import json
from typing import Annotated,Literal,Optional

def load_data():
    with open('patients.json') as f:
        data = json.load(f)
    return data
def save_data(data):
    with open('patients.json','w')as f:
        json.dump(data,f)

app=FastAPI()
class patient(BaseModel):
    id:Annotated[str,Field(...,description="it should be a unique patient id",example="P001")]
    name:Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None,gt=0,lt=120)]
    gender:Annotated[Optional[Literal['male','female','other']],Field(default=None)]
    #Literal is used to restrict input values to a fixed set of allowed options
    height:Annotated[Optional[float],Field(default=None,gt=0,description="height cannot be negative",example=5.9)]
    weight:Annotated[Optional[float],Field(default=None,gt=0,description="weight cannot be negative",example=70.5)]

    #this is the computed field here we calculate the BMI using height and weight
    @computed_field
    @property
    def bmi(self)->float:
        return round(self.weight/self.height**2,2)


    @computed_field
    @property
    def bmi_categories(self)->str:
        bmi_value=self.bmi
        if bmi_value<18.5:
            return "under-weight"
        elif bmi_value<24.9:
            return "normal-weight"
        elif bmi_value<29.9:
            return "over-weight"
        else:
            return "obesity"
        
#another pydantic model for patient update
class patient_update(BaseModel):
    name:Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None,gt=0,lt=120)]
    gender:Annotated[Optional[Literal['male','female','other']],Field(default=None)]
    height:Annotated[Optional[float],Field(default=None,gt=0)]
    weight:Annotated[Optional[float],Field(default=None,gt=0)]

@app.get("/")
def hello():
    return {'message':'Patient Management System API'}
@app.post('/create')
def create_patient(patient_obj:patient):
    #load existing data
    data =load_data()

    #check if the patient id already exists
    if(patient_obj.id in data):
        raise HTTPException(status_code=400,details="patient id already exists")
    #if new patient id then add the new patient data to the existing data
    #saves the data back to the json file with id as the key 
    data[patient_obj.id] = patient_obj.model_dump(exclude=['id'])

    #svae into the json file
    save_data(data)

    return{"message":"patient created successfully"}

@app.put('/edit/{patient_id}')
def update_patient(
    patient_id:str,
    patient_update:patient_update):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=400,detail="patient not found")

    existing_patient_info=data[patient_id]

    updated_patient_info=patient_update.model_dump(exclude_unset=True)

    for key , value in updated_patient_info.items():
        existing_patient_info[key]=value
    
    existing_patient_info['id']=patient_id
    patient_pydantic_obj=patient(**existing_patient_info)
    existing_patient_info=patient_pydantic_obj.model_dump(exclude='id')
    data[patient_id]= existing_patient_info

    save_data(data)

    return {"message":"patient updated successfully"}