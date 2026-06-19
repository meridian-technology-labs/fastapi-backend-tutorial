from data import WELL_DATA, WellModel, engine
from typing import Any
from request import CreateWellRequest
from response import CreateWellResponse
from sqlmodel import Session


database_session = Session(engine)

class WellService:
    @staticmethod
    def get_all_wells() -> list[dict[str, Any]]:
        return WELL_DATA
    
    @staticmethod
    def get_well_detail(id: int) -> dict[str, Any]:
        result = [well for well in WELL_DATA if well["id"] == id]
        if not result:
            return None
        return result[0]
    
    @staticmethod
    def create_well(well: CreateWellRequest) -> CreateWellResponse:
        well_data = WellModel(
            well_name=well.well_name,
            contractor_company=well.contractor_company,
            fluid_type=well.fluid_type,
            status=well.status,
            block=well.block,
        )
        database_session.add(well_data)
        database_session.commit()
        database_session.refresh(well_data)
        
        return CreateWellResponse(
            id=well_data.id,
            well_name=well_data.well_name,
            contractor_company=well_data.contractor_company,
            fluid_type=well_data.fluid_type,
            status=well_data.status,
            block=well_data.block,
        )

