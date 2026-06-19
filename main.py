from typing import Any
from fastapi import FastAPI, HTTPException, Depends
from request import CreateWellRequest
from response import CreateWellResponse
from auth import get_auth_token
from service import WellService

app = FastAPI()

@app.get("/health", status_code=200)
async def health():
    return {"message": "good and ok"}


@app.get("/well", status_code=200, dependencies=[Depends(get_auth_token)])
async def get_well() -> list[dict[str, Any]]:
    """
    Return all well data
    """
    result = WellService.get_all_wells()
    return result
    

@app.get("/well/{id}", status_code=200, dependencies=[Depends(get_auth_token)])
def get_well_detail(id: int) -> dict[str, Any]:
    result = WellService.get_well_detail(id)
    if not result:
        raise HTTPException(status_code=404, detail="Well not found")
    return result


@app.post("/well", status_code=201, dependencies=[Depends(get_auth_token)])
def create_well(well: CreateWellRequest) -> CreateWellResponse:
    result = WellService.create_well(well)
    return result
