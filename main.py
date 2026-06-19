from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/health")
async def health():
    return {"message": "good and ok"}


@app.get("/well")
async def get_well() -> dict[str, str]:
    """
    Return all well data
    """
    well_data = {
        "well_name": "S1",
        "contractor_company": "Pertamina Hulu Mahakam",
        "fluid_type": "Oil",
        "status": "Producing",
        "block": "Mahakam",
    }
    return well_data
    

@app.get("/well/{id}")
def get_well_detail(id: str) -> dict[str, str]:
    well_data = {
        "id": id,
        "well_name": "S1",
        "contractor_company": "Pertamina Hulu Mahakam",
        "fluid_type": "Oil",
        "status": "Producing",
        "block": "Mahakam",
    }
    return well_data

class WellData(BaseModel):
    id: int
    well_name: str
    contractor_company: str
    fluid_type: str
    status: str
    block: str


@app.post("/well", status_code=201)
def create_well(well: WellData) -> WellData:
    return well
    