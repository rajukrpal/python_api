from sqlalchemy.orm import Session
from app.models.user_model import User
from app.utils.password_handler import hash_password, verify_password
from app.utils.otp_handler import generate_otp
from app.utils.jwt_handler import create_access_token

def signup_user(db: Session, email: str, password: str):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        return {"error": "Email already registered"}

    otp = generate_otp()
    hashed_password = hash_password(password)

    user = User(email=email, password=hashed_password, otp=otp)
    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "OTP generated", "otp": otp}

def verify_otp(db: Session, email: str, otp: str):
    user = db.query(User).filter(User.email == email).first()

    if not user or user.otp != otp:
        return {"error": "Invalid OTP"}

    user.is_verified = True
    user.otp = None
    db.commit()

    token = create_access_token({"user_id": user.id})
    return {"access_token": token}

def login_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        return {"error": "User not found"}

    if not verify_password(password, user.password):
        return {"error": "Invalid credentials"}

    if not user.is_verified:
        return {"error": "User not verified"}

    token = create_access_token({"user_id": user.id})
    return {"access_token": token}