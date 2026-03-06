from pydantic import BaseModel

class ClienteSchema(BaseModel):
    nombre: str
    telefono: str
    email: str
