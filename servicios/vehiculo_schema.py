from pydantic import BaseModel

class VehiculoSchema(BaseModel):
    marca: str
    modelo: str
