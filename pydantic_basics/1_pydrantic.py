# def insert_data(name:str,age:int):
#     if age<0:
#         raise ValueError("age cannot be negative")
#     elif type(name) is not str or type(age)is not int :
#         raise ValueError("invalid data types")
#     else:
#         print(f"Name: {name}, Age: {age}")

#     print("inserted data successfully")

# insert_data("John Doe",30)


# def update_data(name:str,age:int):
#     if type(name) is not str or type(age)is not int :
#         raise ValueError("invalid data types")
#     else:
#         print(f"Name: {name}, Age: {age}")

#     print("inserted data successfully")

# insert_data("John Doe",30)

from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class patient(BaseModel):
   # TYPE VALIDATION
   # by the help of Field() we can add constraints to the fields or custom validation
   # field() can be used to attach metadata
   name:Annotated[str,Field(min_length=2,max_length=50,description="name of the patient",example="John Doe")]
   age:int
   weight:Annotated[float,Field(gt=0,description="weight cannot be negative",strict=True,example=70.5)]
   married:Annotated[bool,Field(default=False,description="marital status of the patient",example=False)]
   allergies:Optional[List[str]] =None# here we cannot write list only we have to specify the type of elements in the list
   contact_info:Dict[str,str]
   email:EmailStr
   linkedin_url:Optional[AnyUrl]=None
# here in the allergies we have specified it is List because it is a list with the values as strings
# we can use the Optional to specify the field is optional and can be None
def insert_data(patient_obj:patient):
   print(patient_obj.name)
   print(patient_obj.age)
   print(patient_obj.weight)
   print(patient_obj.married)
   print(patient_obj.allergies)
   print(patient_obj.contact_info)
   print(patient_obj.email)
   print(patient_obj.linkedin_url)
   print("inserted data successfully")



patient_info={
   "name":"sidhi",
   "age":22,
   "weight":67.5,
   "married":False,
   # "allergies":["pollen","dust"],
   "contact_info":{"email":"sidhi@example.com","phone":"123-456-7890"},
   "email":"sidhi@gmail.com"
   }
patient1=patient(**patient_info)#**patient_info is used to unpack the dictionary and pass the values as keyword arguments to the patient model

insert_data(patient1)
