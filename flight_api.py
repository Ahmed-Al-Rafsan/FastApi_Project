from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
app=FastAPI()
flight_test=[
    {"id":1, "test_name": "Landing practice","duration_minutes": 25,"reason_note":"sick pilot"},
    {"id":2, "test_name": "Landing practice","duration_minutes": 30},
     {"id":3, "test_name": "Landing practice","duration_minutes": 55}
    ]
class ReadModel(BaseModel):
    id: int
    test_name : str
    duration_minutes : int
@app.get("/flight_test", response_model=list[ReadModel])
def read_test():
    return flight_test


@app.get("/flight_test/{test_id}")
def read_test_id(test_id : int):
    for record in flight_test:
        if record["id"]==test_id:
            return record
    raise HTTPException(status_code=404,detail= " Item Not Found")


class Flight_Test(BaseModel):
    id: int
    test_name : str
    duration_minutes : int =Field(gt=0)
@app.post("/flight_test",status_code=201)
def add_flight_test(flight_record:Flight_Test):
    record=flight_record.model_dump()
    flight_test.append(record)
    return record 


class UpdateFlightRecord(BaseModel):
    test_name : str
    duration_minutes : int = Field(gt=0)
@app.put("/flight_test/{test_id}")
def Update_Flight_Record(test_id:int,update_flight_record:UpdateFlightRecord):
    record=read_test_id(test_id)
    record.update(update_flight_record.model_dump())
    return record


@app.delete("/flight_test/{test_id}")
def delete_flight_record(test_id:int):
    record=read_test_id(test_id)
    flight_test.remove(record)
    return record


