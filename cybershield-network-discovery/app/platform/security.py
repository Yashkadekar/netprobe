from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.platform.config import platform_config

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{platform_config.API_V1_STR}/auth/login")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=platform_config.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, platform_config.SECRET_KEY, algorithm=platform_config.ALGORITHM)

def check_role_permission(user_role: str, required_role: str = "ANALYST") -> bool:
    role_hierarchy = {"GUEST": 1, "AUDITOR": 2, "ANALYST": 3, "ADMIN": 4}
    return role_hierarchy.get(user_role.upper(), 0) >= role_hierarchy.get(required_role.upper(), 3)
