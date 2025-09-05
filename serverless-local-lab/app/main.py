
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os, datetime

app = FastAPI(title="Serverless Demo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Hello from serverless demo 👋",
        "utc_time": datetime.datetime.utcnow().isoformat() + "Z",
        "pod": os.environ.get("HOSTNAME", "local"),
    }

@app.get("/echo/{text}")
def echo(text: str):
    return {"you_said": text, "len": len(text)}
