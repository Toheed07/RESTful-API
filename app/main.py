from fastapi import FastAPI
from api.v1.admin import router as admin_router
import uvicorn
from fastapi import Request
import time

app = FastAPI()

app.include_router(admin_router, prefix="/api/v1/admin", tags=["admin"])


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    print(f"Process time: {process_time}")
    return response


@app.get("/")
def read_root():
    return {"message": "Hello, World code hero!"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)