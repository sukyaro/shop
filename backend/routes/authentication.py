from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import User, Token
import hashlib 
import secrets
import datetime
import os
from modules.currentUser import get_session, get_current_user
from schemas.schema import refreshForm, loginForm, registerForm, TokenForm, GoogleAuthRequest
from modules.Authentication import Authentication
from sqlalchemy import update
from google.oauth2 import id_token
from google.auth.transport import requests
from jose import jwt
from datetime import datetime, timedelta
from config import GOOGLE_CLIENT_ID, JWT_ALGORITHM, JWT_SECRET


router = APIRouter(
    prefix="/authentication",
    tags=["authentication"],
)
jwtAuthentication = Authentication()

@router.post('/register')
async def register(registerData: registerForm, session: AsyncSession = Depends(get_session)):
    print("We got the data", registerData.username)
    resp = await session.execute(select(User).where(User.email == registerData.email))
    user = resp.scalar_one_or_none()
    
    if user:
        print("This user already exists")
        raise HTTPException(status_code = 400, detail = "This username already exists")
    
    if (len(registerData.password) < 8 or len(registerData.password) > 16):
        print("The password cannot be that")
        raise HTTPException(status_code = 400, detail = "Password must be between 8 and 16 characters")
    
    salt = os.getenv("SALT")
    saltedPassword = f'{registerData.password}:{salt}'
    hashedPassword = hashlib.sha256(saltedPassword.encode()).hexdigest()
    newUser = User(
        userName = registerData.username,
        userNickName = registerData.userNickName,
        email = registerData.email,
        authProvider = "local",
        userPassword = hashedPassword,
        userCreatedAt = datetime.utcnow()
    )
    session.add(newUser)
    await session.commit()
    return{"message": "User created successfully"}


@router.post("/google")
async def google_login(data: GoogleAuthRequest, session: AsyncSession = Depends(get_session)):
    print("Received Google login request")
    # print(data.token)
    try:
        
        print("Server UTC time:", datetime.utcnow())
        print("Starting Google verification")
        
        idinfo = id_token.verify_oauth2_token(
            data.token,
            requests.Request(),
            GOOGLE_CLIENT_ID,
            clock_skew_in_seconds=30
        )
        email = idinfo["email"]
        name = idinfo.get("name")
        
        payload = {
            "sub": email,
            "iat": datetime.utcnow(),
            "exp": datetime.utcnow() + timedelta(days=7)
        }
        
        accessToken = jwt.encode(
            payload,
            JWT_SECRET,
            algorithm=JWT_ALGORITHM
        )
        
        resp = await session.execute(select(User).where(User.email == email))
        user = resp.scalar_one_or_none()
    
        if user is None:
            user = User(
                userName = name,
                userNickName = "",
                email = email,
                authProvider = "google",
                userPassword = None,
                userCreatedAt = datetime.utcnow()
            )
            session.add(user)
            await session.commit()
            await session.refresh(user)
    
        while True:
            refreshToken = secrets.token_urlsafe(56)
            existingToken = (await session.execute(select(Token).where(Token.bearerTokenID == refreshToken))).scalar_one_or_none()

            if existingToken is None:
                break

        tokenRecord = Token(
            userID = user.userID,
            bearerTokenID = accessToken,
            refreshTokenID = refreshToken,
            isActive = True
        )
        session.add(tokenRecord)
        await session.commit()

            
        return {
            "type": "Bearer",
            "id": user.userID,
            "token": accessToken,
            "refresh_token": refreshToken,
            "expires_at": payload["exp"]
        }
        
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    
@router.post("/login")
async def login(loginData: loginForm, session: AsyncSession = Depends(get_session)):
    resp = await session.execute(select(User).where(User.email == loginData.email))
    user: User = resp.scalars().first() 
    print("Logging the user in")
    
    if not user:
        raise HTTPException(status_code=400, detail="User with this email does not exist")
  
    if user.userPassword == None: # type: ignore
        print("The user cannot be logged in")
        raise HTTPException(status_code=400, detail="This user has been signed up with Google")
        
    salt = os.getenv("SALT")
    saltedPassword = f'{loginData.password}:{salt}'
    hashedPassword = hashlib.sha256(saltedPassword.encode()).hexdigest()
    print(user.email)
    print(hashedPassword)
    print(user.userPassword)
    print("Salt:", salt)
    if hashedPassword == (user.userPassword): # pyright: ignore[reportOptionalMemberAccess]
        accessToken, expiry = jwtAuthentication.create_access_token(user.userID) # type: ignore
        refresh_token = secrets.token_urlsafe(56)

        while True:
            if not (await session.execute(select(Token).where(Token.bearerTokenID == refresh_token))).scalar_one_or_none():
                break
            else:
                refresh_token = secrets.token_urlsafe(56)

        refreshTokenObject = Token(refreshTokenID=refresh_token, bearerTokenID=accessToken, userID=user.userID, isActive=True)
        session.add(refreshTokenObject)
        await session.commit()
  
        return {
            "type": "Bearer",
            "id": user.userID,
            "token": accessToken,
            "refresh_token": refresh_token,
            "expires_at": expiry
        }
  
    raise HTTPException(status_code=401, detail="Incorrect password or username invalid")
    