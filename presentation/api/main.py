from fastapi import FastAPI

from presentation.api.routes import router
from presentation.api.middleware import api_key_middleware

app = FastAPI(title="Payment Service")

app.middleware("http")(api_key_middleware)

app.include_router(router, prefix="/api/v1")
