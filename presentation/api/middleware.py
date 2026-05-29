from fastapi import Request, HTTPException


API_KEY = "super-secret-key"


async def api_key_middleware(request: Request, call_next):
    if request.url.path.startswith("/docs"):
        return await call_next(request)

    api_key = request.headers.get("X-API-Key")

    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    return await call_next(request)
