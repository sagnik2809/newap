import uvicorn
from fastapi import FastAPI
from src.routers import router
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router=router)

@app.get("/")
async def root():
    """Service check function."""
    return {"message": "Service is running."}


@app.get("/health-check")
async def health_check():
    """Health check function."""
    return {"health": "OK"}

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, host="0.0.0.0", port=5507)