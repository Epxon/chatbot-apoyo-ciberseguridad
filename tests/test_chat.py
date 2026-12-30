import unittest
from unittest.mock import patch

import httpx

from backend.app import main


class ChatTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        main.sesiones.clear()
        self.cliente = httpx.AsyncClient(
            transport=httpx.ASGITransport(app=main.app),
            base_url="http://test",
        )

    async def asyncTearDown(self):
        await self.cliente.aclose()
        main.sesiones.clear()

    async def test_archivos(self):
        for ruta in ("/", "/archivos/estilos.css", "/archivos/chat.js",
                     "/archivos/robot.svg", "/archivos/usuario.svg"):
            respuesta = await self.cliente.get(ruta)
            self.assertEqual(respuesta.status_code, 200, ruta)

    async def test_consulta_y_sesion(self):
        with patch.object(main, "consultar_hermes", return_value="Revisa el remitente.") as servicio:
            respuesta = await self.cliente.post("/api/consulta", json={"mensaje": "Recibí un SMS"})
            self.assertEqual(respuesta.json()["respuesta"], "Revisa el remitente.")
            self.assertIn("chatbot_sesion", self.cliente.cookies)
            await self.cliente.post("/api/consulta", json={"mensaje": "Tenía un enlace"})
            self.assertEqual(len(servicio.call_args.args[1]), 2)
        await self.cliente.post("/api/terminar-sesion")
        self.assertFalse(main.sesiones)
        self.assertNotIn("chatbot_sesion", self.cliente.cookies)

    async def test_validacion_y_error(self):
        respuesta = await self.cliente.post("/api/consulta", json={"mensaje": " "})
        self.assertEqual(respuesta.status_code, 400)
        with patch.object(main, "consultar_hermes", side_effect=main.ErrorHermes()):
            respuesta = await self.cliente.post("/api/consulta", json={"mensaje": "Hola"})
            self.assertEqual(respuesta.status_code, 503)
