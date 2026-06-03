
from fastapi import FastAPI
from contextlib import asynccontextmanager
from modules.database import init_db, close_db, init_db_sync
from fastapi.middleware.cors import CORSMiddleware
from models import User, Token
from routes import authentication
from pydantic import BaseModel
from google.oauth2 import id_token
from google.auth.transport import requests
from jose import jwt
from datetime import datetime, timedelta


@asynccontextmanager
async def lifespan(app: FastAPI):
	init_db_sync()
	await init_db()
	yield
	await close_db()

app = FastAPI(title="Basic FastAPI", lifespan=lifespan)

origins = [
	"http://127.0.0.1:5173",
	"http://localhost:5173"
]


app.add_middleware(
	CORSMiddleware,
	allow_origins=origins,      
	allow_credentials=True,     
	allow_methods=["*"],
	allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Backend running"}


app.include_router(authentication.router)