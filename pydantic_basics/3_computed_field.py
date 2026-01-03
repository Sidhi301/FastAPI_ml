from pydantic import BaseModel,EmailStr, field_validator,model_validator,computed_field
from typing import List,Dict,Optional
class patient(BaseModel):
    name:str
    age:int 
    weight:float
    height:float
    email:EmailStr
    # allergies:list[str]
    # married:bool
    # contact_info:Dict[str,str]

#computed field for BMI dynamically
    @computed_field
    @property
    def bmi(self)->float:
        bmi_value=self.weight/(self.height/100)**2
        return round(bmi_value,2)

def updtate_data(patient_obj:patient):
    print(patient_obj.name)
    print(patient_obj.age)
    print(patient_obj.weight)
    print(patient_obj.height)
    print("bmi:",patient_obj.bmi) # accessing computed field
  
   
    print("updated data successfully")
patient_info={
    "name":"sidhi",
    "age":22,
    "weight":67.5,
    "height":175.0,
    "email":"sidhi@gmail.com"}
patient1=patient(**patient_info)
updtate_data(patient1)