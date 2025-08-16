from fastapi import HTTPException, Depends ,APIRouter
from sqlalchemy.orm import Session
from ..schemas.customer import CustomerCreate, CustomerLogin, CustomerLogOut
from ..dbConnect import get_db
from ..models.customer import Customer
from ..auth.auth_utils import hash_password, verify_password
from ..auth.jwtAuthentication import create_access_token, decode_access_token

router = APIRouter( prefix="/auth", tags=["Authentication"])

# User Signup
@router.post("/signup")
def signup(customer : CustomerCreate , db: Session = Depends(get_db)):
    existing_customer = db.query(Customer).filter(Customer.email == customer.email).first()
    if existing_customer:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_customer = Customer(
        email = customer.email,
        name = customer.name,
        phone = customer.phone,
        address = customer.address,
        gst_number = customer.gst_number,
        passwordHash = hash_password(customer.passwordHash)

    )
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    return {"message": "Customer created successfully", "customer_id": new_customer.id}

#login
@router.post("/login")
def login (customer: CustomerLogin , db : Session = Depends(get_db)) : 
    exsiting_customer = db.query(Customer).filter(Customer.email == customer.email).first()
    if not exsiting_customer or not verify_password(customer.password , exsiting_customer.passwordHash):
        raise HTTPException(status_code=400, detail="Invalid email or password")
    print(customer.email , "harsh sharma")
    token = create_access_token({"sub": str(customer.email)})
    return {"access_token": token, "token_type": "bearer"}

#logout
@router.post("/logout")
def logout():
    return {"message": "Logged out successfully"}