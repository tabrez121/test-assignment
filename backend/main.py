from fastapi import FastAPI
import fastapi
from model import Messsage
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

messsage = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/send_message")
def create_message(message:Messsage):
    messsage.append(message)
    return {"message": "Message received successfully"}

@app.get("/get_messages")
def get_message():
    return messsage