# main.py — starter skeleton
from fastapi import FastAPI
from dotenv import load_dotenv
import os

load_dotenv()
app = FastAPI(title="Crop Advisor API")

@app.get("/health")
def health():
    return {"status": "ok", "version": "0.1"}
