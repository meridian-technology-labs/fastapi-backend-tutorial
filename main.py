from response import CreateWellResponse
from typing import Any
from fastapi import FastAPI, HTTPException, Depends
from data import WELL_DATA
from request import CreateWellRequest, UpdateWellRequest
from auth import get_auth_token
from service import WellService

app = FastAPI()

@app.get("/health", status_code=200)
async def health():
    return {"message": "good and ok"}


@app.get("/well", status_code=200, dependencies=[Depends(get_auth_token)])
async def get_well() -> list[CreateWellResponse]:
    """
    Return all well data
    """
    results = WellService.get_all_wells()

    response = [CreateWellResponse(
        id=result.id,
        well_name=result.well_name,
        contractor_company=result.contractor_company,
        fluid_type=result.fluid_type,
        status=result.status,
        block=result.block,
    ) for result in results]
    return response
    

@app.get("/well/{id}", status_code=200, dependencies=[Depends(get_auth_token)])
def get_well_detail(id: int) -> CreateWellResponse:
    result = WellService.get_well_detail(id)
    if not result:
        raise HTTPException(status_code=404, detail="Well not found")
    response = CreateWellResponse(
        id=result.id,
        well_name=result.well_name,
        contractor_company=result.contractor_company,
        fluid_type=result.fluid_type,
        status=result.status,
        block=result.block,
    )
    return response


@app.post("/well", status_code=201, dependencies=[Depends(get_auth_token)])
def create_well(well: CreateWellRequest) -> CreateWellResponse:
    result = WellService.create_well(well)
    response = CreateWellResponse(
        id=result.id,
        well_name=result.well_name,
        contractor_company=result.contractor_company,
        fluid_type=result.fluid_type,
        status=result.status,
        block=result.block,
    )
    return response

@app.delete("/well/{id}", status_code=204, dependencies=[Depends(get_auth_token)])
def delete_well(id: int) -> None:
    result = WellService.delete_well(id)
    if not result:
        raise HTTPException(status_code=404, detail="Well not found")
    return None

@app.put("/well/{id}", status_code=201, dependencies=[Depends(get_auth_token)])
def update_well(id: int, well: UpdateWellRequest) -> CreateWellResponse:
    result = WellService.update_well(id, well)
    if not result:
        raise HTTPException(status_code=404, detail="Well not found")
    response = CreateWellResponse(
        id=result.id,
        well_name=result.well_name,
        contractor_company=result.contractor_company,
        fluid_type=result.fluid_type,
        status=result.status,
        block=result.block,
    )
    return response