from fastapi import FastAPI ,Request
from fastapi.middleware.cors import CORSMiddleware
from app.dbConnect import Base, engine
from app.routes import auth_routes
from app.config import settings
from fastapi.responses import JSONResponse
Base.metadata.create_all(bind=engine)
print("LOADED SETTINGS:", settings.model_dump())
print(settings.DATABASE_URL)
#print(settings.SECRET_KEY

app = FastAPI(title="SBEP API ")

app.include_router(auth_routes.router)

@app.get("/")
async def root():
    return {"messeage": "Welcome to the SBEP API!"}

@app.exception_handler(Exception)
async def all_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"error": str(exc)}
    )