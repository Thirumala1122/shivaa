from fastapi import FastAPI

app = FastAPI()

users = []

@app.get("/")
def home():
    return {"message": "User API Working"}

# GET - View all users
@app.get("/users")
def get_users():
    return users

# POST - Register user
@app.post("/register")
def register(user: dict):
    users.append(user)
    return {"message": "User Registered Successfully"}

# PUT - Update password
@app.put("/update/{username}")
def update_user(username: str, data: dict):
    for user in users:
        if user["username"] == username:
            user["password"] = data["password"]
            return {"message": "Password Updated"}
    return {"message": "User Not Found"}

# DELETE - Delete user
@app.delete("/delete/{username}")
def delete_user(username: str):
    for user in users:
        if user["username"] == username:
            users.remove(user)
            return {"message": "User Deleted"}
    return {"message": "User Not Found"}

# Login
@app.post("/login")
def login(data: dict):
    for user in users:
        if (
            user["username"] == data["username"]
            and user["password"] == data["password"]
        ):
            return {"message": "Login Successful"}

    return {"message": "Invalid Username or Password"}