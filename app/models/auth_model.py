from pydantic import BaseModel
from typing import Optional


class UserAuth(BaseModel):
    username: str
    email: str
    disabled: Optional[bool] = False

class UserInDb(UserAuth):
    hashed_password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None