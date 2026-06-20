from data import WELL_DATA, WellModel, engine
from typing import Any
from request import CreateWellRequest, UpdateWellRequest
from response import CreateWellResponse
from sqlmodel import Session, select


database_session = Session(engine)

class WellService:
    @staticmethod
    def get_all_wells() -> list[WellModel]:
        well_data = database_session.exec(select(WellModel)).all()
        return well_data
    
    @staticmethod
    def get_well_detail(id: int) -> WellModel | None:
        well_data = database_session.exec(select(WellModel).where(WellModel.id == id)).first()
        if not well_data:
            return None
        return well_data
    
    @staticmethod
    def create_well(well: CreateWellRequest) -> WellModel:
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
        
        return well_data

    @staticmethod
    def delete_well(id: int) -> WellModel:
        well_data = database_session.exec(select(WellModel).where(WellModel.id == id)).first()
        if not well_data:
            return None
        database_session.delete(well_data)
        database_session.commit()
        return well_data

    @staticmethod
    def update_well(id: int, well: UpdateWellRequest) -> WellModel:
        well_data = database_session.exec(select(WellModel).where(WellModel.id == id)).first()
        if not well_data:
            return None
        
        update_data = well.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(well_data, key, value)
            
        database_session.add(well_data)
        database_session.commit()
        database_session.refresh(well_data)
        return well_data