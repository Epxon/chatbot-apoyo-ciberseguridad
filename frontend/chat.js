const formulario = document.getElementById("formularioConsulta");
const consulta = document.getElementById("consulta");
const conversacion = document.getElementById("conversacion");
const mensajeError = document.getElementById("mensajeError");
const estadoEnvio = document.getElementById("estadoEnvio");
const botonLimpiar = document.getElementById("botonLimpiar");
const botonTerminar = document.getElementById("botonTerminar");
const botonEnviar = document.querySelector(".boton-enviar");
let ocupado = false;

document.getElementById("cerrarAviso").addEventListener("click", () => {
    document.getElementById("avisoSeguridad").hidden = true;
    conversacion.focus();
});

function desplazarChat() {
    conversacion.scrollTop = conversacion.scrollHeight;
}

function crearMensaje(autor) {
    const fila = document.createElement("article");
    fila.className = "fila-mensaje mensaje-" + autor;
    const avatar = document.createElement("img");
    avatar.className = "avatar";
    avatar.alt = "";
    avatar.src = autor === "usuario" ? "/archivos/usuario.svg" : "/archivos/robot.svg";
    const burbuja = document.createElement("div");
    burbuja.className = "burbuja";
    const nombre = document.createElement("strong");
    nombre.textContent = autor === "usuario" ? "Tú" : "Chatbot";
    burbuja.append(nombre);
    fila.append(avatar, burbuja);
    conversacion.append(fila);
    desplazarChat();
    return burbuja;
}

function mostrarTexto(burbuja, texto) {
    const contenido = document.createElement("p");
    contenido.textContent = texto;
    burbuja.replaceChildren(burbuja.querySelector("strong"), contenido);
    desplazarChat();
}

function mostrarError(texto) {
    mensajeError.textContent = texto;
    mensajeError.hidden = false;
}

function limpiarError() {
    mensajeError.textContent = "";
    mensajeError.hidden = true;
}

function establecerOcupado(valor) {
    ocupado = valor;
    botonEnviar.disabled = valor;
    botonTerminar.disabled = valor;
}

async function enviarConsulta(texto, burbujaExistente = null) {
    if (ocupado) return;
    establecerOcupado(true);
    limpiarError();
    if (!burbujaExistente) crearMensaje("usuario").append(crearParrafo(texto));
    const burbuja = burbujaExistente || crearMensaje("chatbot");
    burbuja.replaceChildren(burbuja.querySelector("strong"));
    const indicador = document.createElement("p");
    indicador.className = "indicador";
    const rueda = document.createElement("span");
    rueda.className = "rueda";
    rueda.setAttribute("aria-hidden", "true");
    indicador.append(rueda, document.createTextNode("Estoy procesando tu consulta…"));
    burbuja.append(indicador);
    desplazarChat();
    try {
        const respuesta = await fetch("/api/consulta", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            credentials: "same-origin",
            body: JSON.stringify({ mensaje: texto })
        });
        const datos = await respuesta.json();
        if (!respuesta.ok || typeof datos.respuesta !== "string") {
            throw new Error("No pude completar tu consulta. Intenta nuevamente.");
        }
        mostrarTexto(burbuja, datos.respuesta);
    } catch (error) {
        mostrarTexto(burbuja, "No pude completar tu consulta. Puedes reintentar o recuperar el texto.");
        const acciones = document.createElement("div");
        acciones.className = "acciones";
        const reintentar = document.createElement("button");
        reintentar.type = "button";
        reintentar.textContent = "Reintentar";
        reintentar.addEventListener("click", () => {
            enviarConsulta(texto, burbuja);
        });
        const recuperar = document.createElement("button");
        recuperar.type = "button";
        recuperar.textContent = "Recuperar texto";
        recuperar.addEventListener("click", () => {
            if (consulta.value && consulta.value !== texto) {
                mostrarError("Tu campo contiene otro texto. Guárdalo o límpialo antes de recuperar la consulta.");
                consulta.focus();
                return;
            }
            consulta.value = texto;
            limpiarError();
            consulta.focus();
        });
        acciones.append(reintentar, recuperar);
        burbuja.append(acciones);
    } finally {
        establecerOcupado(false);
        desplazarChat();
    }
}

function crearParrafo(texto) {
    const parrafo = document.createElement("p");
    parrafo.textContent = texto;
    return parrafo;
}

formulario.addEventListener("submit", (evento) => {
    evento.preventDefault();
    if (ocupado) return;
    const texto = consulta.value.trim();
    if (!texto) {
        mostrarError("Escribe una consulta antes de enviarla.");
        consulta.focus();
        return;
    }
    consulta.value = "";
    enviarConsulta(texto);
});

consulta.addEventListener("input", limpiarError);
botonLimpiar.addEventListener("click", () => {
    consulta.value = "";
    limpiarError();
    consulta.focus();
});

botonTerminar.addEventListener("click", async () => {
    if (ocupado) return;
    establecerOcupado(true);
    limpiarError();
    try {
        const respuesta = await fetch("/api/terminar-sesion", {
            method: "POST",
            credentials: "same-origin"
        });
        if (!respuesta.ok) throw new Error("No se pudo terminar la conversación.");
        conversacion.replaceChildren();
        mostrarTexto(crearMensaje("chatbot"), "Bienvenido. Puedes escribir una duda sobre un correo electrónico o mensaje de texto sospechoso.");
        consulta.value = "";
        estadoEnvio.textContent = "Conversación terminada.";
        consulta.focus();
    } catch (error) {
        mostrarError("No se pudo terminar la conversación. Intenta nuevamente.");
    } finally {
        establecerOcupado(false);
    }
});
