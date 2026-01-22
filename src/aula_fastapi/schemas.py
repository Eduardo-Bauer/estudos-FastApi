from pydantic import BaseModel, EmailStr


class Message(BaseModel):
    message: str


class UserPrivate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserDB(UserPrivate):
    id: int


class UserPublic(BaseModel):
    id: int
    username: str
    email: EmailStr


class UserList(BaseModel):
    users: list[UserPublic]
