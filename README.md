
# EPXON - Chatbot de apoyo en ciberseguridad para adultos mayores

## Descripción
Es un proyecto de tesis que tiene como objetivo diseñar, desarrollar y evaluar un chatbot accesible para orientar a adultos mayores sobre posibles riesgos de ciberseguridad.

## Tecnologías
- Python
- FastAPI
- HTML, CSS y JavaScript
- Visual Studio Code
- Git y GitHub

## Estructura del proyecto
- `backend/`: lógica del chatbot y procesamiento de consultas.
- `frontend/`: interfaz de usuario.
- `docs/`: documentación técnica.
- `tests/`: pruebas del sistema.

## Ejecutar el proyecto

Desde la carpeta principal, instalar las dependencias:

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

Iniciar el servidor:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --app-dir backend
```

Abrir en el navegador:

http://127.0.0.1:8000/

