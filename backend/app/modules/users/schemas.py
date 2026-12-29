from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field



class UserCreate(BaseModel):
    email: EmailStr
    first_name: str = Field(min_length=1, max_length=70)
    lastname: str | None = Field(default = None, max_length=70)
    password: str = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    email: EmailStr
    first_name: str
    last_name: str | None
    created_at: datetime
    
