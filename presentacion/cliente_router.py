from fastapi import APIRouter
from servicios.registro_schema import RegistroSchema
from negocio.cliente_service import registrar_cliente_vehiculo

router = APIRouter()

@router.post("/registrar-cliente-vehiculo", summary="Registrar")
def registrar(data: RegistroSchema):
    return registrar_cliente_vehiculo(data.cliente, data.vehiculo)