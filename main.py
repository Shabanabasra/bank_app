from fastapi import FastAPI
from account import router

app = FastAPI()

# Include account routes
app.include_router(router, prefix="/account")

@app.get("/")
async def read_root():
    return {"Hello": "world"}
