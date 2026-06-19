from pydantic import BaseModel

class CreateWellRequest(BaseModel):
    well_name: str
    contractor_company: str
    fluid_type: str
    status: str
    block: str