from pydantic import BaseModel
import datetime
from typing import Optional

class UserFetch(BaseModel):
    userName: str
    userNickName: str
    email: str
    userCreatedAt: datetime.datetime
    
    class Config:
        from_attributes = True
        

class loginForm(BaseModel):
	email: str
	password: str

class registerForm(BaseModel):
	username: str
	userNickName: str
	email: str
	password: str

class refreshForm(BaseModel):
	token: str

class TokenForm(BaseModel):
	token: str
	platform: str
 
class GoogleAuthRequest(BaseModel):
    token: str