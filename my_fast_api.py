from fastapi import FastAPI

app = FastAPI(title="My First FastAPI App")


@app.get("/")
def read_root():
    return {"message": "Welcome to my first FastAPI application!"}


@app.get("/greet/{name}")
def greet_user(name: str, excited: bool = False):
    greeting = f"Hello, {name}!" if excited else f"Hello, {name}."
    return {
        "name": name,
        "excited": excited,
        "greeting": greeting,
    }
