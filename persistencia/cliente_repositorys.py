from base_datos.conexion import get_connection

def crear_cliente(nombre, telefono, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO cliente (nombre, telefono, email) VALUES (%s, %s, %s)",
        (nombre, telefono, email)
    )
    conn.commit()
    cliente_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return cliente_id
