from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import Annotated

from .. import models, database, auth
from ..schemas import Token, AdminCreate

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

# Dependency to get DB session


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/login", response_model=Token)
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(get_db)
):
    # Find admin by username
    admin = db.query(models.Admin).filter(
        models.Admin.username == form_data.username).first()
    if not admin or not auth.verify_password(form_data.password, admin.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": admin.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/register-admin", status_code=status.HTTP_201_CREATED)
def register_admin(admin_data: AdminCreate, db: Session = Depends(get_db)):
    """
    Endpoint to create the first admin. 
    In production, this should be protected or removed after setup.
    """
    # Check if admin already exists
    existing_admin = db.query(models.Admin).filter(
        models.Admin.username == admin_data.username).first()
    if existing_admin:
        raise HTTPException(
            status_code=400,
            detail="Username already registered"
        )

    hashed_password = auth.get_password_hash(admin_data.password)
    new_admin = models.Admin(username=admin_data.username,
                             hashed_password=hashed_password)
    db.add(new_admin)
    db.commit()
    db.refresh(new_admin)
    return {"msg": "Admin created successfully"}
