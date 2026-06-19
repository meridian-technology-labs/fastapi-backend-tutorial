from pydantic import BaseModel

class WellRequest(BaseModel):
    id: int
    well_name: str
    contractor_company: str
    fluid_type: str
    status: str
    block: str