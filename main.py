from fastapi import FastAPI,Path ,HTTPException,Query
import json
app = FastAPI()

#function to load patient data from a JSON file
def load_data():
    with open('patients.json') as f:
        data = json.load(f)
    return data


#route to return a simple JSON response

@app.get("/")
def read_root():
    return {"message": "patient management system API"}
@app.get("/about")
def about():
    return{"message" : "a fully functional api to manage patient records"}

@app.get('/view')
def view():
    data=load_data()
    return data
@app.get("/patient/{patient_id}")
def patient_detail(patient_id: str=Path(..., description="The ID of the patient to retrieve", example="P001")):

    data = load_data()
    if patient_id in data :
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")
    
#sorting in basic of the height , weight and age 


@app.get("/sort")
def sort_patient(
    sort_by: str = Query(...,description="sort on basis of height or weigth or BMI",example="height"),
    order: str = Query('asc',description="order can be asc or dsc")):
    valid_fields=['height','weight','age']
    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=400,
            detail=f"invalid field to sort , select from{valid_fields}")
    
    if order not in['asc','dsc']:
        raise HTTPException(
            status_code=400,
            detail="order must be either 'asc' or 'dsc'")
    data = load_data()
    sorting_order= True  if order =='asc' else False
    sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=not sorting_order) # reverse = True for descending order & False for ascending order
    return sorted_data


    