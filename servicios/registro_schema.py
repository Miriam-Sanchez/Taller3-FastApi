from pydantic import BaseModel
from servicios.cliente_schema import ClienteSchema
from servicios.vehiculo_schema import VehiculoSchema

class RegistroSchema(BaseModel):
    cliente: ClienteSchema
    vehiculo: VehiculoSchema
