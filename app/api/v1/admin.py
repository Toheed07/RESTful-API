from fastapi import APIRouter, Request
from fastapi import HTTPException
from models.admin import Admin
from services.admin import generate_number
from core.config.limit import limiter


router = APIRouter()

@router.get("/")
@limiter.limit("2/minute")
def read_root(request: Request):
    return {"message": "Hello, World code hero! from admin"}


@router.post("/", response_model=Admin)
def create_admin(admin: Admin):
    try:    
        number = generate_number()
        return {
                "username": admin.username,
                "email": admin.email,
                "password": admin.password,
                "number": number
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
