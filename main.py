from __future__ import annotations

import uvicorn
from fastapi import FastAPI

from fast_jwt.routers import router

app = FastAPI()
app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080, workers=1, log_config="log_config.yaml")
