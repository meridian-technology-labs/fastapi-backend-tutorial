from data import WELL_DATA
from typing import Any
from request import WellRequest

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
    def create_well(well: WellRequest) -> WellRequest:
        return well

