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

temp =patient1.model_dump(include=['name'])
# same as we can use the exclude parameter to exclude certain fields from the serialized output
#FOR NESTED MODELS : exculude={'address':['state']}
print(temp)
print(type(temp))


