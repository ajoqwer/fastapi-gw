from typing import List, Optional
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from starlette.middleware import P
from db.models import User


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    pw_bytes = password.encode("utf-8")[:72]
    pw_str = pw_bytes.decode("utf-8")
    return pwd_context.hash(pw_str)


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    return db.scalar(select(User).where(User.username == username))


def authenticate_user(db: Session, username: str, password: str) -> Optional[User]:
    user = get_user_by_username(db, username)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user


def create_demo_users(db: Session) -> None:
    """Create demo users if database is empty"""
    try:
        existing_count = db.scalar(select(func.count()).select_from(User))
        if existing_count is None:
            existing = db.scalar(select(User))
            if existing is not None:
                return
        if existing_count and existing_count > 0:
            return
        demo_users = [
            User(username="alice", hashed_password=get_password_hash("secret"), roles="user"),
            User(username="admin", hashed_password=get_password_hash("admin123"), roles="admin,user"),
        ] 
        db.add_all(demo_users)
        db.commit()
    except IntegrityError:
        db.rollback()


def parse_roles(roles_str: str) -> List[str]:
    return [r.strip() for r in roles_str.split(",") if r.strip()]