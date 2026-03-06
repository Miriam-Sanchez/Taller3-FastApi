from base_datos.conexion import get_connection

def crear_vehiculo(cliente_id, marca, modelo):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO vehiculo (cliente_id, marca, modelo) VALUES (%s, %s, %s)",
        (cliente_id, marca, modelo)
    )
    conn.commit()
    vehiculo_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return vehiculo_id