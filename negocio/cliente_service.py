from persistencia.cliente_repositorys import crear_cliente
from persistencia.vehiculo_repository import crear_vehiculo

def registrar_cliente_vehiculo(cliente_data, vehiculo_data):
    cliente_id = crear_cliente(cliente_data.nombre, cliente_data.telefono, cliente_data.email)
    vehiculo_id = crear_vehiculo(cliente_id, vehiculo_data.marca, vehiculo_data.modelo)
    return {
        "mensaje": "Registrado exitosamente",
        "cliente_id": cliente_id,
        "vehiculo_id": vehiculo_id
    }