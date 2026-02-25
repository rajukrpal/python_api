from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user_schema import SignupSchema, OTPVerifySchema, LoginSchema
from app.services.auth_service import signup_user, verify_otp, login_user

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
def signup(data: SignupSchema, db: Session = Depends(get_db)):
    return signup_user(db, data.email, data.password)

@router.post("/verify-otp")
def verify(data: OTPVerifySchema, db: Session = Depends(get_db)):
    return verify_otp(db, data.email, data.otp)

@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    return login_user(db, data.email, data.password)