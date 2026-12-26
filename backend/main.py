import os

import httpx
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

from .assist import assistant
from .identity import identity

app = FastAPI(title="Career assistant", version="1.0.0")


class Query(BaseModel):
    action: str = Field(max_length=50)
    fields: dict[str, str]


@app.get("/health")
def health():
    return {"service": "assistant"}


@app.post("/v1/assist")
def assist(c: Query, actor=Depends(identity)):
    text = c.fields.get("text", "").strip()
    if not 0 < len(text) <= 5000:
        raise HTTPException(422, "Add some context first")
    try:
        r = httpx.get(
            os.environ["CATALOG_URL"] + "/v1/jobs", timeout=2, trust_env=False
        )
        r.raise_for_status()
        if r.headers.get("x-assistance") != "enabled":
            raise HTTPException(403, "Assistant disabled")
        return assistant(c.action, text, r.json()["jobs"])
    except httpx.RequestError:
        raise HTTPException(503, "Catalog unavailable")
