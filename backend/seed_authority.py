import getpass

from sqlalchemy import select

from app.core.db import SessionLocal
from app.core.security import hash_password
from app.models.user import Role, User

email = input("Authority email: ").strip().lower()
name = input("Full name: ").strip()
password = getpass.getpass("Password (min 8 chars): ")
if len(password) < 8:
    raise SystemExit("Password too short")

with SessionLocal() as db:
    if db.scalar(select(User).where(User.email == email)):
        raise SystemExit("That email already exists")
    db.add(User(email=email, full_name=name, password_hash=hash_password(password), role=Role.authority))
    db.commit()
print("Authority account created.")