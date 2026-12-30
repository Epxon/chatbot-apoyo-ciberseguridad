
import unicodedata


# Fuentes oficiales seleccionadas en INV-02 y DIS-04
FUENTES = {
    "CONDUSEF-01": {
        "nombre": "CONDUSEF - Tipos de fraude",
        "url": "https://www.condusef.gob.mx/index.php/guias?p=tipos-de-fraude"
    },
    "CONDUSEF-02": {
        "nombre": "CONDUSEF - Cuídate del smishing",
        "url": "https://www.condusef.gob.mx/index.php?idc=2451&idcat=3&p=contenido"
    },
    "CERT-01": {
        "nombre": "Guardia Nacional CERT-MX - Mensajes fraudulentos",
        "url": "https://www.gob.mx/gncertmx/articulos/protegete-de-mensajes-fraudulentos"
    },
    "INCIBE-01": {
        "nombre": "INCIBE - Información sobre phishing",
        "url": "https://www.incibe.es/sites/default/files/docs/poster-phishing.pdf"
    },
    "FTC-01": {
        "nombre": "FTC - Reconocer y evitar el phishing",
        "url": "https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams"
    },
    "FTC-02": {
        "nombre": "FTC - Qué hacer después de una estafa",
        "url": "https://consumer.ftc.gov/articles/what-do-if-you-were-scammed"
    }
}


# Señales documentadas en DIS-04
SENALES = [
    {
        "id": "SR-01",
        "nombre": "Solicitud de información personal o bancaria",
        "explicacion": (
            "El mensaje pide información privada que otra persona "
            "podría utilizar para intentar acceder a tus cuentas."
        ),
        "patrones": [
            "datos personales", "datos bancarios",
            "numero de tarjeta", "numero de cuenta",
            "informacion financiera"
            "mis datos", "di mis datos",
            "comparti informacion", "informacion personal"
        ],
        "fuentes": ["CONDUSEF-01", "FTC-01"]
    },
    {
        "id": "SR-02",
        "nombre": "Solicitud de contraseñas, NIP o códigos",
        "explicacion": (
            "Compartir una contraseña o un código de seguridad "
            "podría permitir que otra persona entre a tu cuenta."
        ),
        "patrones": [
            "contrasena", "codigo de verificacion",
            "codigo de seguridad", "nip", "clave de acceso",
            "token bancario"
        ],
        "fuentes": ["CONDUSEF-01", "FTC-01"]
    },
    {
        "id": "SR-03",
        "nombre": "Enlaces sospechosos o inesperados",
        "explicacion": (
            "Un enlace inesperado podría llevarte a una página "
            "falsa que intenta obtener tus datos."
        ),
        "patrones": [
            "enlace", "link", "vinculo", "http://",
            "https://", "www.", "pagina para verificar",
            "pagina para actualizar"
        ],
        "fuentes": ["CONDUSEF-02", "CERT-01", "INCIBE-01"]
    },
    {
        "id": "SR-04",
        "nombre": "Posible suplantación de identidad",
        "explicacion": (
            "Que un mensaje mencione a una institución "
            "no demuestra que realmente provenga de ella."
        ),
        "patrones": [
            "se hace pasar", "supuestamente del banco",
            "dice ser de", "remitente diferente",
            "correo diferente", "correo falso",
            "suplantacion"
        ],
        "fuentes": ["CONDUSEF-01", "INCIBE-01"]
    },
    {
        "id": "SR-05",
        "nombre": "Urgencia, presión o amenazas",
        "explicacion": (
            "El mensaje podría intentar presionarte para que "
            "actúes sin comprobar primero la información."
        ),
        "patrones": [
            "urgente", "inmediatamente", "de inmediato",
            "bloquear", "bloqueada", "bloqueo",
            "suspender", "suspendida", "ultima oportunidad",
            "24 horas"
        ],
        "fuentes": ["CONDUSEF-01", "CERT-01", "FTC-01"]
    },
    {
        "id": "SR-06",
        "nombre": "Alertas inesperadas de cuentas o pagos",
        "explicacion": (
            "Una alerta inesperada podría utilizarse para "
            "conseguir que respondas o compartas información."
        ),
        "patrones": [
            "cargo no reconocido", "cargo desconocido",
            "movimiento desconocido", "movimiento sospechoso",
            "transaccion no autorizada", "pago rechazado",
            "actividad sospechosa"
        ],
        "fuentes": ["CONDUSEF-02", "FTC-01"]
    },
    {
        "id": "SR-07",
        "nombre": "Archivos o descargas inesperadas",
        "explicacion": (
            "Abrir archivos o descargar aplicaciones inesperadas "
            "puede representar un riesgo para tu dispositivo."
        ),
        "patrones": [
            "archivo adjunto", "adjunto", "descargar",
            "descarga", "instalar aplicacion",
            "factura desconocida", "documento adjunto"
        ],
        "fuentes": ["CERT-01", "INCIBE-01", "FTC-01"]
    },
    {
        "id": "SR-08",
        "nombre": "Premios o beneficios inesperados",
        "explicacion": (
            "Algunas estafas utilizan premios inesperados "
            "para conseguir información o solicitar pagos."
        ),
        "patrones": [
            "ganaste", "gane un premio", "premio",
            "loteria", "regalo", "sorteo",
            "reclamar beneficio", "felicidades ganaste"
        ],
        "fuentes": ["CONDUSEF-02", "FTC-01"]
    },
    {
        "id": "SR-09",
        "nombre": "Pagos o transferencias inesperadas",
        "explicacion": (
            "Antes de enviar dinero por una solicitud inesperada, "
            "conviene verificarla directamente con la institución."
        ),
        "patrones": [
            "transferencia", "transferir dinero",
            "depositar dinero", "haz un deposito",
            "realizar un pago", "pagar para evitar",
            "enviar dinero"
            "hice una transferencia", "hice un pago"
        ],
        "fuentes": ["CONDUSEF-01", "FTC-01"]
    },
    {
        "id": "SR-10",
        "nombre": "Canales de contacto no verificados",
        "explicacion": (
            "Es más seguro utilizar un medio de contacto "
            "obtenido directamente de la institución."
        ),
        "patrones": [
            "llama al numero", "llamar al numero",
            "numero del mensaje", "numero que aparece",
            "contacta por whatsapp", "escribe a este numero",
            "responde a este numero"
        ],
        "fuentes": ["CERT-01", "FTC-01"]
    }
]


RECOMENDACIONES_PREVENTIVAS = [
    "No abras enlaces ni archivos que no esperabas recibir.",
    "No compartas contraseñas, NIP, códigos ni datos bancarios.",
    "Comprueba la solicitud desde la aplicación, página o teléfono "
    "oficial que ya conozcas.",
    "No realices pagos o transferencias sin verificar la solicitud."
]

RECOMENDACIONES_POSTERIORES = [
    "Si compartiste una contraseña, cámbiala desde el servicio oficial "
    "y activa la verificación en dos pasos cuando esté disponible.",
    "Si compartiste información bancaria o realizaste un pago, "
    "comunícate cuanto antes con tu banco mediante un canal oficial.",
    "Si abriste un archivo sospechoso, utiliza herramientas de "
    "seguridad actualizadas para revisar el dispositivo.",
    "Si solamente abriste un enlace, explica qué ocurrió después "
    "para recibir una orientación más apropiada."
]


def normalizar(texto):
    texto = texto.lower()

    texto = unicodedata.normalize("NFD", texto)

    return "".join(
        letra for letra in texto
        if unicodedata.category(letra) != "Mn"
    )


def recuperar_informacion(mensaje, historial=None):
    """
    Selecciona información relacionada con la consulta.

    Las coincidencias sirven para recuperar documentos,
    no para confirmar que existe un fraude.
    """

    historial = historial or []

    # Consultar también las últimas entradas del usuario
    anteriores = [
        item["content"]
        for item in historial
        if item.get("role") == "user"
        and isinstance(item.get("content"), str)
    ]

    texto = normalizar(
        " ".join(anteriores[-4:] + [mensaje])
    )

    resultados = []

    for senal in SENALES:

        coincidencias = sum(
            1 for patron in senal["patrones"]
            if normalizar(patron) in texto
        )

        if coincidencias > 0:
            resultados.append((coincidencias, senal))

    resultados.sort(
        key=lambda resultado: resultado[0],
        reverse=True
    )

    # Limitar el contenido enviado al modelo
    seleccionadas = [
        senal for _, senal in resultados[:5]
    ]

    identificadores = set()

    for senal in seleccionadas:
        identificadores.update(senal["fuentes"])

    # Las recomendaciones posteriores solo se utilizarán
    # si se conoce que el usuario realizó alguna acción.
    if seleccionadas:
        identificadores.update(["FTC-01", "FTC-02"])

    fuentes = [
        {
            "id": identificador,
            **FUENTES[identificador]
        }
        for identificador in FUENTES
        if identificador in identificadores
    ]

    return {
        "senales": seleccionadas,
        "preventivas": RECOMENDACIONES_PREVENTIVAS,
        "posteriores": RECOMENDACIONES_POSTERIORES,
        "fuentes": fuentes
    }
