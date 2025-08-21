
from fastapi import FastAPI
from manager import manager
from fastapi.encoders import jsonable_encoder
from bson import ObjectId


app = FastAPI()


db=manager()
data=db.data_of_json()


@app.get("/")
def home():
    return {"message": "hello"}

@app.get("/data")
def get_data():
    return jsonable_encoder(data, custom_encoder={ObjectId: str})





