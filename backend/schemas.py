from pydantic import BaseModel


# =========================
# User Schemas
# =========================
class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str


class UserOut(UserBase):
    id: int

    class Config:
        from_attributes = True   # ✅ replaces orm_mode=True in Pydantic v2


# =========================
# Token Schemas
# =========================
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


# =========================
# Item Schemas
# =========================
class ItemBase(BaseModel):
    title: str
    description: str | None = None


class ItemCreate(ItemBase):
    pass


class ItemOut(ItemBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True
