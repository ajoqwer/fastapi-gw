from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from db.database import get_db
from db.action import authenticate_user, parse_roles
from auth.jwt import Token, UserDTO, create_access_token, get_current_user, require_roles

router = APIRouter()


@router.post("/token", response_model=Token)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    roles_list = parse_roles(user.roles)
    access_token = create_access_token({"sub": user.username, "roles": roles_list})
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=UserDTO)
def read_me(current_user: UserDTO = Depends(get_current_user)):
    return current_user


@router.get("/admin")
def admin_only(current_user: UserDTO = Depends(require_roles(["admin"]))):
    return {"message": f"hello admin {current_user.username}"}
