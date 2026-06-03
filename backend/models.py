from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from modules.database import Base

class User(Base):
    __tablename__ = "Users"
    
    userID = Column(Integer, primary_key=True, index=True)
    userName = Column(String, nullable=False)
    userNickName = Column(String, nullable=True)
    email = Column(String, unique=True, nullable=False)
    authProvider = Column(String, nullable=False)
    userPassword = Column(String, nullable=True)
    userCreatedAt = Column(DateTime, default=datetime.utcnow)
    
    
class Token(Base):
    __tablename__ = "Tokens"
    
    refreshTokenID = Column(String, primary_key=True, nullable=False)
    bearerTokenID = Column(String, primary_key=True, nullable=False)
    userID = Column(Integer, ForeignKey("Users.userID"), primary_key=True, nullable=False)
    createdAt = Column(DateTime, default=datetime.utcnow, nullable=False)
    isActive = Column(Boolean, default=True, nullable=False)
    