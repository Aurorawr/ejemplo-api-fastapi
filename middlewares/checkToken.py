from fastapi import HTTPException, Request
from jose import jwt, JWTError
import os

ALGORITH = "HS256"

def checkToken(request: Request):
    authHeader = request.headers.get("Authorization")
    if authHeader == None or not "Bearer" in authHeader:
        raise HTTPException(status_code=401, detail="Bearer token ausente")
    
    token = authHeader[7:]
    try:
        jwt.decode(token, os.getenv("JWT_SECRET"))
    except JWTError:
        raise HTTPException(status_code=401, detail="Bearer token inválido")
