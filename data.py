from sqlmodel import Field, SQLModel, create_engine


class WellModel(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    well_name: str
    contractor_company: str
    fluid_type: str
    status: str
    block: str

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)

SQLModel.metadata.create_all(engine)

WELL_DATA = [
    {
        "id": 1,
        "well_name": "S1",
        "contractor_company": "Pertamina Hulu Mahakam",
        "fluid_type": "Oil",
        "status": "Producing",
        "block": "Mahakam",
    },
    {
        "id": 2,
        "well_name": "A1",
        "contractor_company": "Kangean Energy",
        "fluid_type": "Gas",
        "status": "Producing",
        "block": "MD",
    },
    {
        "id": 3,
        "well_name": "M2",
        "contractor_company": "Petrofirst",
        "fluid_type": "Oil",
        "status": "Producing",
        "block": "MD",
    },
]