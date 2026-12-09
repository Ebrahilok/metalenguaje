"""Exportadores de Cuestiona: JSON y HTML (HU-08).

Los dos reciben un Cuestionario que ya pasó el validador sin errores y
devuelven texto; la consola es la que decide dónde guardarlo.

- a_json: todo el cuestionario, con respuestas, para usarlo en otra
  aplicación (contrato de la HT-03, sección 2).
- a_html: una página que el alumno abre en el navegador y contesta. No
  necesita internet ni instalar nada, porque todo va dentro del archivo.

Para que las respuestas correctas no se vean en el código de la página
(HU-08 CA5), la página no guarda la respuesta sino su "huella" SHA-256: un
texto de 64 letras que sale de la respuesta pero del que no se puede
regresar a ella. Al calificar, la página saca la huella de lo que contestó
el alumno y la compara. A cada huella se le agrega una "sal" (un texto al
azar) para que la misma respuesta no dé la misma huella en dos preguntas o
en dos exportaciones distintas.

Esto no es seguridad de verdad: alguien que sepa programar podría probar
cada opción contra la huella. Sirve para que la respuesta no aparezca a
simple vista, que es lo que pide la historia.
"""

import base64
import hashlib
import html
import json
import re
import secrets

from .interprete import normalizar
from .modelo import Cuestionario, Pregunta


# ----------------------------------------------------------------------
# JSON

def _pregunta_a_dict(pregunta: Pregunta) -> dict:
    datos = {"tipo": pregunta.tipo, "enunciado": pregunta.enunciado, "puntos": pregunta.puntos}
    if pregunta.tipo == "opcion":
        datos["opciones"] = [{"texto": o.texto, "correcta": o.correcta} for o in pregunta.opciones]
    elif pregunta.tipo == "vf":
        datos["respuesta"] = pregunta.respuesta_vf
    else:
        datos["aceptadas"] = list(pregunta.aceptadas)
    datos["explicacion"] = pregunta.explicacion
    datos["linea"] = pregunta.linea
    return datos


def a_dict(cuestionario: Cuestionario) -> dict:
    return {
        "titulo": cuestionario.titulo,
        "aleatorio": cuestionario.aleatorio,
        "total_puntos": cuestionario.total_puntos(),
        "secciones": [
            {
                "nombre": s.nombre,
                "total_puntos": s.total_puntos(),
                "preguntas": [_pregunta_a_dict(p) for p in s.preguntas],
            }
            for s in cuestionario.secciones
        ],
    }


def a_json(cuestionario: Cuestionario) -> str:
    """El cuestionario completo en JSON (HU-08 CA1 y CA2)."""
    return json.dumps(a_dict(cuestionario), ensure_ascii=False, indent=2) + "\n"


# ----------------------------------------------------------------------
# HTML

def huella(sal: str, valor: str) -> str:
    """La huella SHA-256 que también calcula la página (función sha256 del JavaScript)."""
    return hashlib.sha256(f"{sal}|{valor}".encode("utf-8")).hexdigest()


def _valores_correctos(pregunta: Pregunta) -> list[str]:
    """Lo que la página compara para saber si la respuesta está bien."""
    if pregunta.tipo == "opcion":
        # El número de la opción en el archivo, empezando en 0.
        return [str(i) for i, o in enumerate(pregunta.opciones) if o.correcta]
    if pregunta.tipo == "vf":
        return ["v" if pregunta.respuesta_vf else "f"]
    return sorted({normalizar(a) for a in pregunta.aceptadas})


def _b64(texto: str | None) -> str | None:
    if texto is None:
        return None
    return base64.b64encode(texto.encode("utf-8")).decode("ascii")


def _puntos(n: int) -> str:
    return f"{n} punto" if n == 1 else f"{n} puntos"


def a_html(cuestionario: Cuestionario, sal: str | None = None) -> str:
    """Una página para contestar el cuestionario en el navegador (HU-08 CA3 a CA5).

    sal se puede fijar para que las pruebas den siempre la misma página.
    """
    sal = sal or secrets.token_hex(8)
    e = html.escape
    datos = {"aleatorio": cuestionario.aleatorio, "secciones": [], "preguntas": []}
    partes = []
    numero = 0
    total_preguntas = len(cuestionario.preguntas())

    for s_indice, seccion in enumerate(cuestionario.secciones):
        datos["secciones"].append(seccion.nombre)
        partes.append(f'<section class="seccion" data-seccion="{s_indice}">')
        partes.append(f"<h2>{e(seccion.nombre)} <small>{_puntos(seccion.total_puntos())}</small></h2>")
        for pregunta in seccion.preguntas:
            numero += 1
            pid = f"p{numero}"
            sal_pregunta = f"{sal}{pid}"
            datos["preguntas"].append({
                "id": pid,
                "tipo": pregunta.tipo,
                "puntos": pregunta.puntos,
                "seccion": s_indice,
                "sal": sal_pregunta,
                "huellas": [huella(sal_pregunta, v) for v in _valores_correctos(pregunta)],
                "opciones": len(pregunta.opciones),
                "exp": _b64(pregunta.explicacion),
            })
            partes.append(f'<fieldset class="pregunta" id="{pid}">')
            partes.append(
                f'<legend><span class="num">Pregunta {numero}</span> '
                f'<span class="valor">{_puntos(pregunta.puntos)}</span></legend>'
            )
            partes.append(f'<p class="enunciado">{e(pregunta.enunciado)}</p>')
            if pregunta.tipo == "opcion":
                partes.append('<div class="opciones">')
                for i, opcion in enumerate(pregunta.opciones):
                    partes.append(
                        f'<label><input type="radio" name="{pid}" value="{i}"> '
                        f"<span>{e(opcion.texto)}</span></label>"
                    )
                partes.append("</div>")
            elif pregunta.tipo == "vf":
                partes.append('<div class="opciones">')
                partes.append(f'<label><input type="radio" name="{pid}" value="v"> <span>Verdadero</span></label>')
                partes.append(f'<label><input type="radio" name="{pid}" value="f"> <span>Falso</span></label>')
                partes.append("</div>")
            else:
                partes.append(
                    f'<input type="text" class="abierta" name="{pid}" autocomplete="off" '
                    f'aria-label="Respuesta de la pregunta {numero}">'
                )
            partes.append('<p class="retro" hidden></p>')
            partes.append("</fieldset>")
        partes.append("</section>")

    valores = {
        "TITULO": e(cuestionario.titulo),
        "RESUMEN": e(
            f"{total_preguntas} pregunta{'' if total_preguntas == 1 else 's'}, "
            f"{_puntos(cuestionario.total_puntos())} en total."
        ),
        "PREGUNTAS": "\n".join(partes),
        # "</" se escapa para que un texto como "</script>" no cierre el script.
        "DATOS": json.dumps(datos, ensure_ascii=False).replace("</", "<\\/"),
        "SCRIPT": SCRIPT,
    }
    # Se reemplaza todo en una sola pasada para que un texto del docente que
    # diga, por ejemplo, __DATOS__ no se confunda con una marca de la plantilla.
    return re.sub(r"__(TITULO|RESUMEN|PREGUNTAS|DATOS|SCRIPT)__", lambda m: valores[m.group(1)], _PLANTILLA)


# Funciones de JavaScript que tienen que dar lo mismo que huella() y
# normalizar() de Python. La prueba test_js_igual_que_python las compara.
SCRIPT = r"""
function normalizar(texto) {
  var descompuesto = texto.toLowerCase().normalize("NFD");
  var letras = [];
  for (var c of descompuesto) {
    if (/\p{Mn}/u.test(c)) {
      if (c === "̃" && letras.length && letras[letras.length - 1] === "n") letras.push(c);
      continue;
    }
    letras.push(c);
  }
  return letras.join("").normalize("NFC").split(/\s+/).filter(Boolean).join(" ");
}

function sha256(texto) {
  var bytes = new TextEncoder().encode(texto);
  var ascii = "";
  var i, j;
  for (i = 0; i < bytes.length; i++) ascii += String.fromCharCode(bytes[i]);
  function rotar(valor, cuanto) { return (valor >>> cuanto) | (valor << (32 - cuanto)); }
  var maxPalabra = Math.pow(2, 32);
  var resultado = "";
  var palabras = [];
  var bits = ascii.length * 8;
  var h = [], k = [];
  var primos = 0;
  var compuesto = {};
  for (var candidato = 2; primos < 64; candidato++) {
    if (!compuesto[candidato]) {
      for (i = 0; i < 313; i += candidato) compuesto[i] = candidato;
      h[primos] = (Math.pow(candidato, 0.5) * maxPalabra) | 0;
      k[primos++] = (Math.pow(candidato, 1 / 3) * maxPalabra) | 0;
    }
  }
  ascii += "\x80";
  while (ascii.length % 64 - 56) ascii += "\x00";
  for (i = 0; i < ascii.length; i++) {
    j = ascii.charCodeAt(i);
    palabras[i >> 2] |= j << ((3 - i) % 4) * 8;
  }
  palabras[palabras.length] = (bits / maxPalabra) | 0;
  palabras[palabras.length] = bits;
  for (j = 0; j < palabras.length;) {
    var w = palabras.slice(j, j += 16);
    var anterior = h;
    h = h.slice(0, 8);
    for (i = 0; i < 64; i++) {
      var w15 = w[i - 15], w2 = w[i - 2];
      var a = h[0], e = h[4];
      var t1 = h[7]
        + (rotar(e, 6) ^ rotar(e, 11) ^ rotar(e, 25))
        + ((e & h[5]) ^ ((~e) & h[6]))
        + k[i]
        + (w[i] = (i < 16) ? w[i] : (
            w[i - 16]
            + (rotar(w15, 7) ^ rotar(w15, 18) ^ (w15 >>> 3))
            + w[i - 7]
            + (rotar(w2, 17) ^ rotar(w2, 19) ^ (w2 >>> 10))
          ) | 0);
      var t2 = (rotar(a, 2) ^ rotar(a, 13) ^ rotar(a, 22))
        + ((a & h[1]) ^ (a & h[2]) ^ (h[1] & h[2]));
      h = [(t1 + t2) | 0].concat(h);
      h[4] = (h[4] + t1) | 0;
    }
    for (i = 0; i < 8; i++) h[i] = (h[i] + anterior[i]) | 0;
  }
  for (i = 0; i < 8; i++) {
    for (j = 3; j + 1; j--) {
      var b = (h[i] >> (j * 8)) & 255;
      resultado += ((b < 16) ? 0 : "") + b.toString(16);
    }
  }
  return resultado;
}
"""

_PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="Cuestiona">
<title>__TITULO__</title>
<style>
:root {
  --fondo: #f6f7f9; --tarjeta: #ffffff; --texto: #1d2330; --suave: #5b6475;
  --borde: #d8dce3; --acento: #2f5bd3; --bien: #1f7a45; --bien-fondo: #e6f4ec;
  --mal: #b3261e; --mal-fondo: #fbeaea;
}
@media (prefers-color-scheme: dark) {
  :root {
    --fondo: #14171c; --tarjeta: #1d2128; --texto: #e7e9ee; --suave: #a3abba;
    --borde: #353b46; --acento: #8aa8ff; --bien: #6fd39a; --bien-fondo: #17301f;
    --mal: #ff8a80; --mal-fondo: #3a1d1d;
  }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--fondo); color: var(--texto);
  font: 16px/1.5 system-ui, -apple-system, "Segoe UI", Arial, sans-serif; }
main { max-width: 760px; margin: 0 auto; padding: 24px 16px 64px; }
h1 { font-size: 1.6rem; margin: 0 0 4px; }
.resumen { color: var(--suave); margin: 0 0 24px; }
h2 { font-size: 1.15rem; margin: 32px 0 12px; }
h2 small { color: var(--suave); font-weight: normal; font-size: .9rem; }
.pregunta { background: var(--tarjeta); border: 1px solid var(--borde); border-radius: 10px;
  padding: 16px; margin: 0 0 14px; }
.pregunta legend { padding: 0 6px; font-weight: 600; }
.pregunta .valor { color: var(--suave); font-weight: normal; font-size: .9rem; }
.enunciado { margin: 0 0 10px; }
.opciones label { display: flex; gap: 10px; align-items: flex-start; padding: 6px 8px;
  border-radius: 6px; cursor: pointer; }
.opciones label:hover { background: var(--fondo); }
.opciones input { margin-top: 5px; }
.abierta { width: 100%; padding: 8px 10px; font: inherit; color: inherit; background: var(--fondo);
  border: 1px solid var(--borde); border-radius: 6px; }
.pregunta.bien { border-color: var(--bien); background: var(--bien-fondo); }
.pregunta.mal { border-color: var(--mal); background: var(--mal-fondo); }
.retro { margin: 10px 0 0; font-size: .95rem; }
.botones { display: flex; gap: 10px; flex-wrap: wrap; margin-top: 20px; }
button { font: inherit; padding: 10px 18px; border-radius: 8px; border: 1px solid var(--acento);
  background: var(--acento); color: #fff; cursor: pointer; }
button.secundario { background: transparent; color: var(--acento); }
#resultado { background: var(--tarjeta); border: 1px solid var(--borde); border-radius: 10px;
  padding: 16px; margin-top: 20px; }
#resultado h2 { margin-top: 0; }
#resultado ul { margin: 8px 0 0; padding-left: 20px; }
</style>
</head>
<body>
<main>
<h1>__TITULO__</h1>
<p class="resumen">__RESUMEN__ Contesta todas las preguntas y presiona Calificar.</p>
<form id="cuestionario" onsubmit="return false">
__PREGUNTAS__
<div class="botones">
<button type="button" id="calificar">Calificar</button>
<button type="button" id="reiniciar" class="secundario" hidden>Volver a intentar</button>
</div>
</form>
<div id="resultado" hidden></div>
</main>
<script>
var DATOS = __DATOS__;
__SCRIPT__
function decodificar(b64) {
  var binario = atob(b64);
  var bytes = new Uint8Array(binario.length);
  for (var i = 0; i < binario.length; i++) bytes[i] = binario.charCodeAt(i);
  return new TextDecoder().decode(bytes);
}

function revolver(lista) {
  for (var i = lista.length - 1; i > 0; i--) {
    var j = Math.floor(Math.random() * (i + 1));
    var t = lista[i]; lista[i] = lista[j]; lista[j] = t;
  }
  return lista;
}

function numerar() {
  document.querySelectorAll(".pregunta .num").forEach(function (span, i) {
    span.textContent = "Pregunta " + (i + 1);
  });
}

function desordenar() {
  // HU-07 CA4: preguntas revueltas dentro de su sección y opciones revueltas.
  document.querySelectorAll(".seccion").forEach(function (seccion) {
    revolver(Array.from(seccion.querySelectorAll(".pregunta"))).forEach(function (p) {
      seccion.appendChild(p);
    });
  });
  document.querySelectorAll(".opciones").forEach(function (grupo) {
    if (grupo.querySelector('input[value="v"]')) return;
    revolver(Array.from(grupo.children)).forEach(function (o) { grupo.appendChild(o); });
  });
  numerar();
}

function respuestaDe(p) {
  if (p.tipo === "abierta") {
    return normalizar(document.querySelector('input[name="' + p.id + '"]').value);
  }
  var marcada = document.querySelector('input[name="' + p.id + '"]:checked');
  return marcada ? marcada.value : "";
}

function esCorrecta(p, valor) {
  return valor !== "" && p.huellas.indexOf(sha256(p.sal + "|" + valor)) !== -1;
}

function textoCorrecto(p) {
  // Solo se puede decir cuál era la correcta en opcion y vf, probando cada una.
  var candidatos = p.tipo === "vf" ? ["v", "f"] : [];
  for (var i = 0; p.tipo === "opcion" && i < p.opciones; i++) candidatos.push(String(i));
  for (var c of candidatos) {
    if (esCorrecta(p, c)) {
      var input = document.querySelector('input[name="' + p.id + '"][value="' + c + '"]');
      return input.parentElement.querySelector("span").textContent;
    }
  }
  return null;
}

function calificar() {
  var porSeccion = DATOS.secciones.map(function (nombre) { return { nombre: nombre, obtenido: 0, total: 0 }; });
  var obtenido = 0, total = 0, falladas = [];
  DATOS.preguntas.forEach(function (p) {
    var caja = document.getElementById(p.id);
    var retro = caja.querySelector(".retro");
    var valor = respuestaDe(p);
    var bien = esCorrecta(p, valor);
    total += p.puntos;
    porSeccion[p.seccion].total += p.puntos;
    caja.classList.remove("bien", "mal");
    caja.classList.add(bien ? "bien" : "mal");
    var mensajes = [];
    if (bien) {
      obtenido += p.puntos;
      porSeccion[p.seccion].obtenido += p.puntos;
      mensajes.push("Correcta.");
    } else {
      falladas.push(caja.querySelector(".num").textContent);
      mensajes.push(valor === "" ? "Sin contestar." : "Incorrecta.");
      var correcta = textoCorrecto(p);
      if (correcta) mensajes.push("La respuesta correcta es: " + correcta + ".");
      if (p.exp) mensajes.push("Explicación: " + decodificar(p.exp));
    }
    retro.textContent = mensajes.join(" ");
    retro.hidden = false;
  });
  document.querySelectorAll("#cuestionario input").forEach(function (i) { i.disabled = true; });

  var caja = document.getElementById("resultado");
  caja.innerHTML = "";
  var h = document.createElement("h2");
  var porcentaje = total ? Math.round(obtenido * 100 / total) : 0;
  h.textContent = "Calificación: " + obtenido + " de " + total + " puntos (" + porcentaje + "%)";
  caja.appendChild(h);
  var ul = document.createElement("ul");
  porSeccion.forEach(function (s) {
    if (!s.total) return;
    var li = document.createElement("li");
    li.textContent = s.nombre + ": " + s.obtenido + " de " + s.total;
    ul.appendChild(li);
  });
  caja.appendChild(ul);
  var p = document.createElement("p");
  p.textContent = falladas.length ? "Preguntas que estuvieron mal: " + falladas.join(", ") + "." : "Contestaste todas bien.";
  caja.appendChild(p);
  caja.hidden = false;
  document.getElementById("calificar").hidden = true;
  document.getElementById("reiniciar").hidden = false;
  caja.scrollIntoView({ behavior: "smooth" });
}

function reiniciar() {
  document.getElementById("cuestionario").reset();
  document.querySelectorAll("#cuestionario input").forEach(function (i) { i.disabled = false; });
  document.querySelectorAll(".pregunta").forEach(function (c) {
    c.classList.remove("bien", "mal");
    c.querySelector(".retro").hidden = true;
  });
  document.getElementById("resultado").hidden = true;
  document.getElementById("calificar").hidden = false;
  document.getElementById("reiniciar").hidden = true;
  if (DATOS.aleatorio) desordenar();
  window.scrollTo(0, 0);
}

if (typeof document !== "undefined") {
  document.getElementById("calificar").addEventListener("click", calificar);
  document.getElementById("reiniciar").addEventListener("click", reiniciar);
  if (DATOS.aleatorio) desordenar();
}
</script>
</body>
</html>
"""
