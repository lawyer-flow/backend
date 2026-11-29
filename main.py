from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"Hello": "World"}


@app.get("/api/greeting")
async def greeting():
    return {"title": "Hello World"}

@app.get("/api/input/{item}")
async def get_item(item: str):
    return {"item": item}