from datetime import datetime, timedelta, timezone
from typing import Any

from fastapi import HTTPException, status
from jose import JWTError, jwt
from passlib.context import CryptContext

SECRET_KEY = 'dev-secret-change-me'
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

pwd_context = CryptContext(schemes=['pbkdf2_sha256'], deprecated='auto')


class AuthService:
    def __init__(self) -> None:
        self.users = {
            'owner': {
                'username': 'owner',
                'hashed_password': pwd_context.hash('welcome123'),
                'role': 'Owner',
                'name': 'Owner User',
            },
            'manager': {
                'username': 'manager',
                'hashed_password': pwd_context.hash('welcome123'),
                'role': 'Manager',
                'name': 'Manager User',
            },
        }

    def authenticate(self, username: str, password: str) -> dict[str, Any] | None:
        user = self.users.get(username)
        if not user:
            return None
        if not pwd_context.verify(password, user['hashed_password']):
            return None
        return user

    def create_access_token(self, username: str) -> str:
        expires = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        return jwt.encode({'sub': username, 'exp': expires}, SECRET_KEY, algorithm=ALGORITHM)

    def create_refresh_token(self, username: str) -> str:
        expires = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        return jwt.encode({'sub': username, 'type': 'refresh', 'exp': expires}, SECRET_KEY, algorithm=ALGORITHM)

    def decode_token(self, token: str) -> dict[str, Any]:
        try:
            return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        except JWTError as exc:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token') from exc

    def get_current_user(self, token: str) -> dict[str, Any]:
        payload = self.decode_token(token)
        username = payload.get('sub')
        if not username:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token')
        user = self.users.get(username)
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found')
        return user


auth_service = AuthService()
