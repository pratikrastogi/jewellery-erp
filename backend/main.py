from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from app.auth import auth_service

app = FastAPI(title='Jewellery ERP API', version='0.1.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)


@app.get('/health')
def health() -> dict[str, str]:
    return {'status': 'ok'}


@app.get('/api/v1/overview')
def overview() -> dict[str, object]:
    return {
        'today_sales': '₹4,82,000',
        'monthly_sales': '₹24,10,000',
        'today_profit': '₹1,12,500',
        'gold_stock': '128.4g',
        'silver_stock': '560.2g',
    }


@app.post('/api/v1/auth/login')
def login(payload: dict[str, str]) -> dict[str, object]:
    username = payload.get('username')
    password = payload.get('password')
    if not username or not password:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail='username and password are required')

    user = auth_service.authenticate(username, password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')

    access_token = auth_service.create_access_token(user['username'])
    refresh_token = auth_service.create_refresh_token(user['username'])
    return {
        'access_token': access_token,
        'refresh_token': refresh_token,
        'token_type': 'bearer',
        'user': {
            'username': user['username'],
            'name': user['name'],
            'role': user['role'],
        },
    }


@app.get('/api/v1/auth/me')
def me(authorization: str | None = Header(default=None)) -> dict[str, object]:
    if not authorization or not authorization.startswith('Bearer '):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Missing bearer token')
    token = authorization.split(' ', 1)[1]
    user = auth_service.get_current_user(token)
    return {'user': {'username': user['username'], 'name': user['name'], 'role': user['role']}}
