from pydantic import BaseModel,EmailStr, field_validator,model_validator
from typing import List,Dict,Optional
class patient(BaseModel):
    name:str
    age:int 
    email:EmailStr
    allergies:list[str]
    married:bool
    contact_info:Dict[str,str]
#use decorator
#field_validator for single field validation
    @field_validator('email')
    @classmethod
    def validate_email(cls,value):
        valid_domains=['hdfc.com','sbi.com','icici.com']
        domain_name =value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError(f"email domain must be one of {valid_domains}")
        return value


#model_validator for multiple field validation
# if we want multiple field validation we can use model_validator
    @model_validator(mode='after')
    @classmethod
    def validate_emergency_contact(cls,value):
        if value.age>60 and 'emergency_contact'not in value.contact_info:
            raise ValueError("emergency contact should be provided for patients above 60 years")
        else:
            return value


def update_data(patient_obj:patient):
    print(patient_obj.name)
    print(patient_obj.age)
    print(patient_obj.email)
    print(patient_obj.allergies)
    print(patient_obj.married)
    print(patient_obj.contact_info)
    print("updated data successfully")
patient_info={
    "name":"sidhi",
    "age":65,
    "email":"sidhi@hdfc.com",
    "allergies":["pollen","dust"],
    "married":False,
    "contact_info":{"email":"sidhi@gmail.com","phone":"123-456-7890","emergency_contact":"987-654-3210"}
}
patient1=patient(**patient_info)#**patient_info is used to unpack the dictionary and pass the values as keyword arguments to the patient model
update_data(patient1)