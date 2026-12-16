from fastapi import FastAPI

from .routers import PtRouter, FeRouter, AiRouter

app = FastAPI()

app.include_router(PtRouter.router)
app.include_router(FeRouter.router)
app.include_router(AiRouter.router)


@app.get("/")
def read_root():
    # return {"Hello": "World"}
    return {"Tutorial": "https://www.youtube.com/watch?v=xvFZjo5PgG0"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}