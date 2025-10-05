from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def welcome() -> dict:
    return {"message": "Юнусов Динислам"}  # <-- замените на своё имя и фамилию