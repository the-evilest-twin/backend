from fastapi import FastAPI
from backend.internals.EventQueueHandler import EventQueueHandler
from .routers import PtRouter, FeRouter, AiRouter, MockRouter

app = FastAPI()
app.state.action_queue = EventQueueHandler()
app.state.state_queue = EventQueueHandler()

app.include_router(PtRouter.router)
app.include_router(FeRouter.router)
app.include_router(AiRouter.router)
app.include_router(MockRouter.router)


### Mock generation part, can be removed in final version ###
import asyncio
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from .mock.generate_mock import generate_mock_data


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    mock_task = asyncio.create_task(generate_mock_data(app.state))
    try:
        yield
    finally:
        mock_task.cancel()
        try:
            await mock_task
        except asyncio.CancelledError:
            pass

app.router.lifespan_context = lifespan
