
import asyncio
import secrets
import time

from dataclasses import dataclass, field
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .servicio_hermes import consultar_hermes, ErrorHermes


app = FastAPI(
    title="Chatbot de apoyo en ciberseguridad"
)

RAIZ = Path(__file__).resolve().parents[2]
FRONTEND = RAIZ / "frontend"

# Servir los archivos HTML, CSS y JavaScript
app.mount(
    "/archivos",
    StaticFiles(directory=str(FRONTEND)),
    name="archivos"
)


# Configuración del contexto temporal
TIEMPO_SESION = 30 * 60
MAX_MENSAJES = 10


@dataclass
class Sesion:
    historial: list = field(default_factory=list)
    ultimo_uso: float = field(default_factory=time.monotonic)
    bloqueo: asyncio.Lock = field(default_factory=asyncio.Lock)


sesiones = {}


class Consulta(BaseModel):
    mensaje: str


def obtener_sesion(request):

    ahora = time.monotonic()

    # Eliminar sesiones que hayan expirado
    for identificador, sesion in list(sesiones.items()):

        tiempo_transcurrido = ahora - sesion.ultimo_uso

        if tiempo_transcurrido > TIEMPO_SESION:
            if not sesion.bloqueo.locked():
                del sesiones[identificador]

    identificador = request.cookies.get("chatbot_sesion")

    if not identificador or identificador not in sesiones:
        identificador = secrets.token_urlsafe(32)
        sesiones[identificador] = Sesion()

    sesion = sesiones[identificador]
    sesion.ultimo_uso = ahora

    return identificador, sesion


@app.get("/")
def inicio():
    return FileResponse(FRONTEND / "index.html")


@app.get("/salud")
def verificar_salud():
    return {"estado": "correcto"}


@app.post("/api/consulta")
async def recibir_consulta(datos: Consulta, request: Request):

    mensaje = datos.mensaje.strip()

    # Validar que la consulta no esté vacía
    if not mensaje:
        return JSONResponse(
            status_code=400,
            content={
                "detail": "Escribe una consulta antes de enviarla."
            }
        )

    # Evitar consultas excesivamente largas
    if len(mensaje) > 3000:
        return JSONResponse(
            status_code=400,
            content={
                "detail": "Tu consulta es demasiado larga. "
                          "Intenta escribirla más brevemente."
            }
        )

    identificador, sesion = obtener_sesion(request)

    # Evitar que dos solicitudes modifiquen
    # el mismo historial simultáneamente
    async with sesion.bloqueo:

        try:
            respuesta_chatbot, fuentes = await consultar_hermes(
            mensaje,
            sesion.historial[-MAX_MENSAJES:]
)
            

        except ErrorHermes:
            return JSONResponse(
                status_code=503,
                content={
                    "detail": "No pude completar tu consulta "
                              "en este momento. Intenta nuevamente."
                },
                headers={"Cache-Control": "no-store"}
            )

        # Guardar el intercambio solamente en memoria
        sesion.historial.append({
            "role": "user",
            "content": mensaje
        })

        sesion.historial.append({
            "role": "assistant",
            "content": respuesta_chatbot
        })

        # Conservar únicamente los últimos mensajes
        sesion.historial = sesion.historial[-MAX_MENSAJES:]
        sesion.ultimo_uso = time.monotonic()

    respuesta = JSONResponse(
    content={
        "respuesta": respuesta_chatbot,
        "fuentes": fuentes
    },
    headers={"Cache-Control": "no-store"}
    )

    # Cookie temporal para identificar la sesión
    respuesta.set_cookie(
        key="chatbot_sesion",
        value=identificador,
        httponly=True,
        samesite="lax",
        secure=False
    )

    return respuesta


@app.post("/api/terminar-sesion")
def terminar_sesion(request: Request):

    identificador = request.cookies.get("chatbot_sesion")

    if identificador:
        sesiones.pop(identificador, None)

    respuesta = JSONResponse(
        content={
            "mensaje": "La conversación temporal ha terminado."
        }
    )

    respuesta.delete_cookie("chatbot_sesion")

    return respuesta
