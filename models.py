import sqlite3

def validar_login(email, password):
    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE email=? AND password=?",
        (email, password)
    )

    usuario = cursor.fetchone()
    conexion.close()

    return usuario is not None