from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

users = []

@app.post("/users")

def create_user(user: User):
    user_id = len(users) + 1
    user_dict = user.dict()
    user_dict["id"] = user_id
    users.append(user_dict)
    return {"message": "User created successfully", "user": user_dict}


@app.get("/users/{user_id}")

def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    return {"error": "User ID doesnt exist"}

@app.get("/users")
def list_all_users():
    return users


@app.put("/users/{user_id}")
def update_user(user_id: int, updated_data: User):
    for user in users:
        if user["id"] == user_id:
            user["name"] = updated_data.name
            user["age"] = updated_data.age
            return {"message": "Successfully updated", "user": user}
    return {"error": "User ID doesnt exist"}

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for index, user in enumerate(users):
        if user["id"] == user_id:
            users.pop(index)
            return {"message": "User deleted successfully"}
    return {"error": "User ID doesnt exist"}