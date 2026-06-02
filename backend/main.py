# backend/main.py
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv(dotenv_path=r"C:\Users\DAMLA\Desktop\medassist-ai\.env")

from backend.api.routes import router as api_router
from backend.api.auth import router as auth_router

import traceback
from fastapi import Request
from fastapi.responses import JSONResponse

app = FastAPI(
    title="MedAssist API",
    description="Agentic AI Medical Assistant with feedback and memory",
    version="1.0.0"
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print("======== YAPAY ZEKA AJANI HATASI YAKALANDI ========")
    traceback.print_exc()
    print("==================================================")
    return JSONResponse(
        status_code=500,
        content={"message": "Internal Server Error", "detail": str(exc)},
    )


# Register Auth Routes at /auth
app.include_router(auth_router, prefix="/auth")

# Register all API (RAG, feedback, history) at /api
app.include_router(api_router, prefix="/api")

# CORS for frontend (e.g., Streamlit)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Welcome to MedAssist AI API 🚀"}
