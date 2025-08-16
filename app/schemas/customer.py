from pydantic import BaseModel, EmailStr, Field

class Customer(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    address : str = Field(..., min_length=1, max_length=255)
    gst_number: str = Field(..., min_length=15, max_length=15)
    passwordHash: str = Field(..., min_length=8, max_length=128)

class CustomerCreate(Customer):
    passwordHash: str

class CustomerLogin(BaseModel):
    email: EmailStr
    password: str

class CustomerLogOut(Customer):
    id : int

    class Config:
        orm_mode = True