from datetime import datetime, timedelta
from typing import List, Optional
from zoneinfo import ZoneInfo
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session
from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from db.database import get_db
from db.action import get_user_by_username, parse_roles
from db.models import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class Token(BaseModel):
    access_token: str
    token_type: str


class UserDTO(BaseModel):
    id: int
    username: str
    roles: List[str]
    model_config = ConfigDict(from_attributes=True)



def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(ZoneInfo("Asia/Seoul")) + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> UserDTO:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        sub: Optional[str] = payload.get("sub")
        if sub is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user: Optional[User] = get_user_by_username(db, sub)
    if user is None:
        raise credentials_exception
    return UserDTO(id=user.id, username=user.username, roles=parse_roles(user.roles))


def require_roles(required: List[str]):
    def dependency(user: UserDTO = Depends(get_current_user)) -> UserDTO:
        if not set(required).issubset(set(user.roles)):
            raise HTTPException(status_code=403, detail="Not enough permissions")
        return user
    return dependency
