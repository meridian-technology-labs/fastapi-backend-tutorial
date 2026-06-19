from typing import Any
from fastapi import FastAPI, HTTPException, Depends
from data import WELL_DATA
from request import WellRequest
from auth import get_auth_token

app = FastAPI()

@app.get("/health", status_code=200)
async def health():
    return {"message": "good and ok"}


@app.get("/well", status_code=200, dependencies=[Depends(get_auth_token)])
async def get_well() -> list[dict[str, Any]]:
    """
    Return all well data
    """
    return WELL_DATA
    

@app.get("/well/{id}", status_code=200, dependencies=[Depends(get_auth_token)])
def get_well_detail(id: int) -> dict[str, Any]:
    result = [well for well in WELL_DATA if well["id"] == id]
    if not result:
        raise HTTPException(status_code=404, detail="Well not found")
    return result[0]


@app.post("/well", status_code=201, dependencies=[Depends(get_auth_token)])
def create_well(well: WellRequest) -> WellRequest:
    return well
