from fastapi import FastAPI,HTTPException,Path,Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional,List
from motor.motor_asyncio import AsyncIOMotorClient
import os
import asyncio  # noqa: F401
from pydantic.functional_validators import BeforeValidator
from bson import ObjectId
from pymongo import ReturnDocument
from dotenv import load_dotenv
from pymongo import ASCENDING,DESCENDING

app=FastAPI(
    title="demo api's",
    description="a simple api to connect fastapi and mongodb"
)
load_dotenv()
client=AsyncIOMotorClient(os.environ["Mongo_url"])
db=client.hospital
patients_records=db.get_collection("patients")
objectId=Annotated[str,BeforeValidator(str)]
class Patient(BaseModel):
    id: Annotated[Optional[objectId],Field(alias="_id",description='unique identifier for the patient',default=None)]
    name: Annotated[str,Field(...,description='name of the patient')]
    city: str
    age: Annotated[int,Field(...,gt=0,lt=120,description='age of patient')]
    gender: Annotated[Literal['male','female','others'] ,Field(...,description='gender of patient',)]
    height: Annotated[float,Field(...,gt=0,description='height of patient in mtrs')]
    weight: Annotated[float,Field(...,gt=0,description='weight of patient in kgs')]
    
    @computed_field
    @property
    def bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi<18.5:
            return 'underweight'
        elif self.bmi<25:
            return 'normal'
        elif self.bmi<30:
            return 'normal'
        else:
            return 'obese'
        
class patient_update(BaseModel):
    name:Optional[str]=None
    city:Optional[str]=None
    age:Optional[int]=None
    gender:Optional[Literal['male','female','others']]=None
    height:Optional[float]=None
    weight:Optional[float]=None

class patient_response(BaseModel):
    patients:List[Patient]
        
@app.get("/")
def hello():
    return {"message":"patient management system api"}

@app.get("/about")
def about():
    return {"message":"fully functional api to manage patient records"}

@app.get("/view")
async def view():
    return patient_response(patients=await patients_records.find().to_list(1000))

@app.get('/patient/{patient_id}')
async def view_patient(patient_id: str=Path(...)):
    patient=await patients_records.find_one({"_id":ObjectId(patient_id)})
    if patient is None:
        raise HTTPException(status_code=404,detail='patient not found')
    patient["_id"]=str(patient["_id"])
    return JSONResponse(status_code=200,content={"message":f"patient details {patient}"})

@app.get('/sort')
async def sort_patients(sort_by: str=Query(...,description='sort on the basis of height,weight and bmi'),order: str=Query('asc',description='sort in ascending or descending order')):
    valid_fields=['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'invalid field select from{valid_fields}')
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail='invalid order select from asc or desc')
    
    
    sort_order=ASCENDING if order=='asc' else DESCENDING
    cursor=patients_records.find({},{'_id':0}).sort(sort_by,sort_order)
    patients=await cursor.to_list(length=None)
    return JSONResponse(status_code=200,content={"message":f"patients sorted by {sort_by} in {order} order {patients}"})


@app.post('/create')
async def create_patient(patient: Patient):
    patient_new=patient.model_dump(exclude={'id'})
    result=await patients_records.insert_one(patient_new)
    patient_new["_id"]=str(result.inserted_id)
    return JSONResponse(status_code=201,content={"message":f"patient created successfully {patient_new}"})

@app.put("/edit/{patient_id}")
async def update_patient(patient_id: str, patient_u: patient_update):

    existing = await patients_records.find_one({"_id": ObjectId(patient_id)})
    if existing is None:
        raise HTTPException(404, f"patient {patient_id} not found")
    merged = {**existing, **patient_u.model_dump(exclude_none=True)}
    patient_obj = Patient(**merged)
    update_data = patient_obj.model_dump(exclude={"id"})

    if len(update_data) == 0:
        raise HTTPException(400, "No fields provided for update")

    updated_patient = await patients_records.find_one_and_update(
        {"_id": ObjectId(patient_id)},
        {"$set": update_data},
        return_document=ReturnDocument.AFTER
    )

    if updated_patient is None:
        raise HTTPException(404, f"patient {patient_id} not found")

    updated_patient["_id"] = str(updated_patient["_id"])
    return updated_patient

@app.delete('/delete/{patient_id}')
async def delete_patient(patient_id:str):
    res=await patients_records.delete_one({"_id":ObjectId(patient_id)})

    if res.deleted_count==1:
        return JSONResponse(status_code=200,content={"message":f"{patient_id} deleted successfully"})
    return HTTPException(status_code=404,detail="patient not found")
    

    