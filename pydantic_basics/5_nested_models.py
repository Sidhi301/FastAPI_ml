from pydantic import BaseModel
class Address(BaseModel):
    city:str
    state:str
    pin:str

class patient(BaseModel):
    name:str
    age:int
    address:Address

address_info={
    "city":"jeypore",
    "state":"odisha",
    "pin":"764001"
}
address_details=Address(**address_info)
patient_info={
    "name":"sidhi",
    "age":65,
    "address":address_details
    
}
patient1=patient(**patient_info)
print(patient1.name)
print(patient1.age)
print(patient1.address.city)


