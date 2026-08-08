from typing import List

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse

from model import CreateUserRequest, UpdateUserRequest, UserResponse

app = FastAPI()
user_store = {}


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "internal server error", "details": str(exc)},
    )


def find_user(user_id: str) -> dict:
    stored = user_store.get(user_id)
    if stored is None:
        raise HTTPException(status_code=404, detail=f"User '{user_id}' not found")
    return stored


@app.get("/", tags=["health"])
def home():
    return {"status": "healthy"}


@app.get("/users", response_model=List[UserResponse], tags=["users"])
def get_all_users():
    return list(user_store.values())


@app.get("/users/{user_id}", response_model=UserResponse, tags=["users"])
def get_user(user_id: str):
    return find_user(user_id)


@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=["users"])
def create_user(request: CreateUserRequest):
    if request.id in user_store:
        raise HTTPException(status_code=409, detail=f"User '{request.id}' already exists")
    user_store[request.id] = request.dict()
    return user_store[request.id]


@app.put("/users/{user_id}", response_model=UserResponse, tags=["users"])
def update_user(user_id: str, request: UpdateUserRequest):
    existing = find_user(user_id)
    update_data = request.dict(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided to update")
    updated = existing.copy()
    updated.update(update_data)
    user_store[user_id] = updated
    return updated


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["users"])
def delete_user(user_id: str):
    find_user(user_id)
    del user_store[user_id]
    return JSONResponse(status_code=status.HTTP_204_NO_CONTENT, content=None)
