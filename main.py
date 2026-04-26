from fastapi import FastAPI
from pydantic import BaseModel
from database import iniciar_bd, guardar_usuario
from models import validar_login

app = FastAPI()

iniciar_bd()


class Usuario(BaseModel):
    nombre: str
    email: str
    password: str


class Login(BaseModel):
    email: str
    password: str


@app.get("/")
def inicio():
    return {"mensaje": "API de usuarios funcionando 🚀"}


@app.post("/registro")
def registro(usuario: Usuario):
    guardar_usuario(usuario.nombre, usuario.email, usuario.password)
    return {"mensaje": "Usuario registrado correctamente"}


@app.post("/login")
def login(datos: Login):
    valido = validar_login(datos.email, datos.password)

    if valido:
        return {"mensaje": "Inicio de sesión exitoso"}
    else:
        return {"mensaje": "Credenciales incorrectas"}