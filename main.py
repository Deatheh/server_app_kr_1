from fastapi import FastAPI, responses
from models import User, User2, Feedback

data = {"name": "Даниил Казанцев", "id": 1}

feedbacks = []

u = User(**data)

app = FastAPI()
@app.get("/")
async def root():
 return {"message": "Добро пожаловать в моё приложение FastAPI!"}

@app.get("/get-text-file")
async def get_text_file():
    file_path = "index.html"
    return responses.FileResponse(file_path)

@app.post("/calculate")
async def calculate(num1: int, num2: int):
    return {"result": num1 + num2}

@app.get("/users")
async def get_users():
    return u

@app.post("/user")
async def user_adult(user: User2):
    isAdult = False
    if user.age >= 18:
        isAdult = True
    return {"name": user.name, "age": user.age, "is_adult": isAdult}

@app.post("/feedback")
async def feedback(mes: Feedback):
    feedbacks.append(mes)
    return {"message": f"Feedback received. Thank you, {mes.name}!."}