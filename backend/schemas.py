from pydantic import BaseModel
from typing import List, Optional

# Recipe Schemas
class RecipeBase(BaseModel):
    title: str
    description: Optional[str] = None

class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int
    owner_id: int

    class Config:
        #orm_mode = True
        from_attributes = True

# User Schemas
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    recipes: List[Recipe] = []

    class Config:
        orm_mode = True

# JWT Token Schema
class Token(BaseModel):
    access_token: str
    token_type: str