from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models, database, api
from .routers import auth, dashboard

# Tạo bảng database (Dev only)
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Cấu hình CORS
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI"}
