from pydantic import BaseModel

class CreateWellRequest(BaseModel):
    well_name: str
    contractor_company: str
    fluid_type: str
    status: str
    block: str

class UpdateWellRequest(BaseModel):
    well_name: str | None = None
    contractor_company: str | None = None
    fluid_type: str | None = None
    status: str | None = None
    block: str | None = None