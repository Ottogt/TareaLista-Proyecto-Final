#!/usr/bin/env python3
"""Wireframes y PDF de entrega — TareaLista, Proyecto Final 08001620."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / "assets" / "wireframes"
SCREENS = ROOT / "assets" / "screens"
OUT = ROOT / "docs" / "Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf"
REPO = "https://github.com/Ottogt/TareaLista-Proyecto-Final"

WF.mkdir(parents=True, exist_ok=True)
OUT.parent.mkdir(parents=True, exist_ok=True)

INK = "#1c2430"
GREEN = "#1e3a32"
CREAM = "#f6f1e7"
WHITE = "#fffdf8"
SAND = "#f3d7b0"
SAGE = "#d7e4d4"
BLUE = "#d5e2ef"
LINE = "#e4d8c4"
MUTED = "#6d6254"
PAPER = "#f3efe6"

W, H = 390, 844


def load_font(size, bold=False):
    path = (
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if bold
        else "/System/Library/Fonts/Supplemental/Arial.ttf"
    )
    return ImageFont.truetype(path, size)


def center(draw, text, y, font, fill):
    box = draw.textbbox((0, 0), text, font=font)
    x = (W - (box[2] - box[0])) / 2
    draw.text((x, y), text, font=font, fill=fill)


def phone(title):
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, 86), fill=GREEN)
    center(draw, title, 32, load_font(22, True), "#f6f1e7")
    draw.rectangle((0, H - 86, W, H), fill=WHITE)
    draw.line((0, H - 86, W, H - 86), fill=LINE, width=2)
    tabs = [("Inicio", 65), ("Lista", 195), ("Agregar", 325)]
    active = {"INICIO": 0, "LISTA": 1, "AGREGAR": 2, "DETALLE": 1}[title]
    for index, (label, x) in enumerate(tabs):
        color = GREEN if index == active else MUTED
        if index == active:
            draw.rounded_rectangle((x - 46, H - 74, x + 46, H - 16), 16, fill="#efe4d2")
        center_x = x
        draw.ellipse((center_x - 7, H - 66, center_x + 7, H - 52), outline=color, width=2)
        box = draw.textbbox((0, 0), label, font=load_font(13, True))
        draw.text((center_x - (box[2] - box[0]) / 2, H - 46), label, font=load_font(13, True), fill=color)
    return img, draw


def label(draw, text, xy, font=None, fill=MUTED):
    draw.text(xy, text, font=font or load_font(13, True), fill=fill)


def wire_inicio():
    img, draw = phone("INICIO")
    label(draw, "LISTA DE TAREAS", (24, 108), load_font(12, True), "#8a5a32")
    draw.text((24, 128), "Resumen del día", font=load_font(26, True), fill=INK)
    draw.rounded_rectangle((24, 178, 186, 286), 18, fill=SAND)
    label(draw, "PENDIENTES", (38, 194))
    draw.text((38, 216), "3", font=load_font(42, True), fill=INK)
    draw.rounded_rectangle((204, 178, 366, 286), 18, fill=SAGE)
    label(draw, "COMPLETADAS", (218, 194))
    draw.text((218, 216), "2", font=load_font(42, True), fill=INK)
    chips = [("TRABAJO", SAGE), ("CASA", SAND), ("NEGOCIOS", BLUE)]
    for index, (name, color) in enumerate(chips):
        x = 24 + index * 122
        draw.rounded_rectangle((x, 304, x + 112, 362), 14, fill=color)
        label(draw, name, (x + 12, 316), load_font(11, True))
        draw.text((x + 12, 332), "1", font=load_font(18, True), fill=INK)
    draw.rounded_rectangle((24, 380, 366, 434), 16, fill=GREEN)
    center(draw, "Agregar tarea", 394, load_font(18, True), "#f6f1e7")
    draw.text((24, 456), "Pendientes recientes", font=load_font(16, True), fill=INK)
    for index, name in enumerate(("Entregar informe", "Comprar víveres")):
        y = 488 + index * 72
        draw.rounded_rectangle((24, y, 366, y + 60), 16, fill=WHITE)
        draw.ellipse((40, y + 20, 56, y + 36), fill=GREEN if index == 0 else "#c47a3a")
        draw.text((70, y + 16), name, font=load_font(16, True), fill=INK)
    img.save(WF / "01_inicio.png")


def wire_agregar():
    img, draw = phone("AGREGAR")
    draw.text((24, 110), "Nueva tarea", font=load_font(24, True), fill=INK)
    label(draw, "NOMBRE", (24, 168))
    draw.rounded_rectangle((24, 192, 366, 246), 14, fill=WHITE, outline=LINE, width=2)
    draw.text((40, 206), "Título de la tarea", font=load_font(16), fill="#a89884")
    label(draw, "DESCRIPCIÓN", (24, 268))
    draw.rounded_rectangle((24, 292, 366, 420), 14, fill=WHITE, outline=LINE, width=2)
    draw.text((40, 310), "Qué hay que hacer", font=load_font(16), fill="#a89884")
    label(draw, "TIPO", (24, 444))
    chips = [("Trabajo", True), ("Casa", False), ("Negocios", False)]
    for index, (name, selected) in enumerate(chips):
        x = 24 + index * 118
        draw.rounded_rectangle((x, 472, x + 108, 524), 14, fill=SAGE if index == 0 else SAND if index == 1 else BLUE, outline=INK if selected else color_of(index), width=3 if selected else 1)
        box = draw.textbbox((0, 0), name, font=load_font(15, True))
        draw.text((x + (108 - (box[2] - box[0])) / 2, 488), name, font=load_font(15, True), fill=INK)
    draw.rounded_rectangle((24, 560, 366, 618), 16, fill=GREEN)
    center(draw, "Guardar tarea", 576, load_font(18, True), "#f6f1e7")
    img.save(WF / "02_agregar.png")


def color_of(index):
    return (SAGE, SAND, BLUE)[index]


def wire_lista():
    img, draw = phone("LISTA")
    draw.rounded_rectangle((24, 110, 366, 164), 16, fill="#efe4d2")
    draw.rounded_rectangle((30, 116, 192, 158), 14, fill=WHITE)
    center_in(draw, "Pendientes", 30, 192, 128, load_font(15, True), GREEN)
    center_in(draw, "Completadas", 198, 360, 128, load_font(15, True), MUTED)
    rows = [
        ("TRABAJO", "Entregar informe semanal", SAGE, GREEN),
        ("CASA", "Comprar víveres", SAND, "#c47a3a"),
        ("NEGOCIOS", "Llamar al cliente norte", BLUE, "#2f5278"),
    ]
    for index, (tipo, nombre, bg, border) in enumerate(rows):
        y = 186 + index * 150
        draw.rounded_rectangle((24, y, 366, y + 136), 18, fill=bg)
        draw.rectangle((24, y, 32, y + 136), fill=border)
        draw.rounded_rectangle((48, y + 18, 84, y + 54), 10, outline=MUTED, width=2)
        label(draw, tipo, (98, y + 18), load_font(12, True))
        draw.text((98, y + 42), nombre, font=load_font(18, True), fill=INK)
        draw.text((98, y + 74), "Descripción corta de la tarea", font=load_font(14), fill=MUTED)
        draw.text((318, y + 28), "✕", font=load_font(18, True), fill="#8f3d32")
    img.save(WF / "03_lista.png")


def center_in(draw, text, x0, x1, y, font, fill):
    box = draw.textbbox((0, 0), text, font=font)
    x = x0 + ((x1 - x0) - (box[2] - box[0])) / 2
    draw.text((x, y), text, font=font, fill=fill)


def wire_detalle():
    img, draw = phone("DETALLE")
    draw.text((24, 108), "‹", font=load_font(28, True), fill=GREEN)
    draw.rounded_rectangle((24, 156, 130, 190), 16, fill=SAGE)
    center_in(draw, "TRABAJO", 24, 130, 164, load_font(12, True), GREEN)
    draw.rounded_rectangle((140, 156, 260, 190), 16, fill=SAND)
    center_in(draw, "PENDIENTE", 140, 260, 164, load_font(12, True), "#6a3e16")
    draw.text((24, 214), "Entregar informe", font=load_font(26, True), fill=INK)
    draw.text((24, 254), "semanal", font=load_font(26, True), fill=INK)
    label(draw, "DESCRIPCIÓN", (24, 320))
    draw.text((24, 348), "Redactar el avance y enviarlo", font=load_font(16), fill=MUTED)
    draw.text((24, 372), "al equipo antes del viernes.", font=load_font(16), fill=MUTED)
    label(draw, "ESTADO", (24, 424))
    draw.text((24, 450), "Pendiente", font=load_font(18, True), fill=INK)
    draw.rounded_rectangle((24, 510, 366, 568), 16, fill=GREEN)
    center(draw, "Marcar como completada", 526, load_font(16, True), "#f6f1e7")
    draw.rounded_rectangle((24, 584, 366, 642), 16, fill="#8f3d32")
    center(draw, "Eliminar tarea", 600, load_font(16, True), "#fff8f5")
    img.save(WF / "04_detalle.png")


def build_wireframes():
    wire_inicio()
    wire_agregar()
    wire_lista()
    wire_detalle()


FONT = "Body"
FONT_B = "BodyBold"
pdfmetrics.registerFont(TTFont("Body", "/System/Library/Fonts/Supplemental/Arial.ttf"))
pdfmetrics.registerFont(TTFont("BodyBold", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"))

PAGE_W, PAGE_H = letter
MARGIN = 0.7 * inch
PRIMARY = (0.118, 0.227, 0.196)
DARK = (0.11, 0.14, 0.19)
MUTED_RGB = (0.35, 0.33, 0.30)


def footer(c, page):
    c.setFillColorRGB(*MUTED_RGB)
    c.setFont(FONT, 8)
    c.drawString(MARGIN, 0.38 * inch, "Otto Rafael Hernandez Mendia  ·  08001620  ·  TareaLista")
    c.drawRightString(PAGE_W - MARGIN, 0.38 * inch, str(page))


def band(c, title):
    c.setFillColorRGB(*PRIMARY)
    c.rect(0, PAGE_H - 0.78 * inch, PAGE_W, 0.78 * inch, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont(FONT_B, 13)
    c.drawString(MARGIN, PAGE_H - 0.48 * inch, title)


def wrap(c, text, x, y, width, size=10, leading=14, font=FONT, color=DARK):
    c.setFont(font, size)
    c.setFillColorRGB(*color)
    line = ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if c.stringWidth(trial, font, size) <= width:
            line = trial
        else:
            c.drawString(x, y, line)
            y -= leading
            line = word
    if line:
        c.drawString(x, y, line)
        y -= leading
    return y


def bullet_block(c, items, x, y, width):
    for item in items:
        c.setFillColorRGB(*PRIMARY)
        c.circle(x + 3, y + 3, 2, fill=1, stroke=0)
        y = wrap(c, item, x + 14, y, width - 14)
        y -= 4
    return y


def draw_image(c, path, x, y, max_w, max_h):
    img = ImageReader(str(path))
    iw, ih = img.getSize()
    scale = min(max_w / iw, max_h / ih)
    dw, dh = iw * scale, ih * scale
    c.drawImage(img, x + (max_w - dw) / 2, y + (max_h - dh) / 2, width=dw, height=dh, preserveAspectRatio=True, mask="auto")
    return dw, dh


def cover(c):
    c.setFillColorRGB(0.965, 0.945, 0.91)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColorRGB(*PRIMARY)
    c.rect(0, PAGE_H - 2.35 * inch, PAGE_W, 2.35 * inch, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, PAGE_H - 0.62 * inch, "UNIVERSIDAD GALILEO")
    c.setFont(FONT, 10)
    c.drawString(MARGIN, PAGE_H - 0.86 * inch, "Facultad de Ingeniería de Sistemas, Informática y Ciencias de la Computación")
    c.drawString(MARGIN, PAGE_H - 1.08 * inch, "Curso: Aplicaciones Móviles  ·  Proyecto final")
    c.setFont(FONT_B, 26)
    c.drawString(MARGIN, PAGE_H - 1.62 * inch, "TareaLista")
    c.setFont(FONT, 12)
    c.drawString(MARGIN, PAGE_H - 1.92 * inch, "Aplicación para el manejo de listas de tareas  ·  08001620")

    c.setFillColorRGB(1, 1, 1)
    c.roundRect(MARGIN, 3.15 * inch, PAGE_W - 2 * MARGIN, 3.15 * inch, 12, fill=1, stroke=0)
    c.setFillColorRGB(*DARK)
    c.setFont(FONT_B, 13)
    c.drawString(MARGIN + 16, 5.95 * inch, "Datos del estudiante")
    rows = [
        ("Estudiante", "Otto Rafael Hernandez Mendia"),
        ("Carné", "08001620"),
        ("Proyecto", "To-do-list App  ·  Proyecto final"),
        ("Plataforma", "Web móvil  ·  React + Vite"),
        ("Fecha", "6 de diciembre de 2026"),
    ]
    y = 5.58 * inch
    for name, value in rows:
        c.setFont(FONT, 10)
        c.setFillColorRGB(*MUTED_RGB)
        c.drawString(MARGIN + 16, y, name)
        c.setFont(FONT_B, 11)
        c.setFillColorRGB(*DARK)
        c.drawString(MARGIN + 110, y, value)
        y -= 0.38 * inch

    c.setFillColorRGB(*PRIMARY)
    c.roundRect(MARGIN, 0.7 * inch, PAGE_W - 2 * MARGIN, 2.2 * inch, 12, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN + 16, 2.52 * inch, "Contenido")
    c.setFont(FONT, 10)
    items = [
        "1. Repositorio de GitHub y alcance de la aplicación",
        "2. Wireframes de las cuatro pantallas y experiencia de usuario",
        "3. Capturas de la aplicación en funcionamiento",
        "4. Procedimiento para instalarla y probarla",
    ]
    y = 2.22 * inch
    for item in items:
        c.drawString(MARGIN + 16, y, item)
        y -= 0.28 * inch
    footer(c, 1)
    c.showPage()


def repo_page(c):
    band(c, "1. Repositorio y alcance")
    y = PAGE_H - 1.1 * inch
    c.setFillColorRGB(*DARK)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Repositorio")
    y -= 18
    y = wrap(
        c,
        "El código fuente, este documento y las instrucciones de ejecución están en un repositorio público:",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 4
    c.setFillColorRGB(*PRIMARY)
    c.setFont(FONT_B, 10)
    c.drawString(MARGIN, y, REPO)
    y -= 22
    y = wrap(
        c,
        "Para clonar: git clone " + REPO + ".git    y luego entrar a la carpeta tarealista.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
        size=10,
    )
    y -= 10
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Qué cubre respecto al enunciado")
    y -= 18
    y = bullet_block(
        c,
        [
            "Inicio: resumen numérico de tareas pendientes y de tareas completadas, más el desglose por tipo.",
            "Agregar: formulario con nombre, descripción y tipo (trabajo, casa o negocios).",
            "Lista: tareas pendientes, con casilla para marcarlas completadas y botón para eliminarlas. Un filtro muestra también las completadas.",
            "Detalle: al pulsar una tarea se ven el nombre, la descripción, el tipo y el estado (pendiente o completada).",
        ],
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 8
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Tecnología")
    y -= 18
    y = wrap(
        c,
        "Se usó una aplicación web móvil con React y Vite, el mismo enfoque de la Unidad 5. "
        "Los datos se guardan en el navegador con localStorage, así que no hace falta un servidor ni una cuenta. "
        "En una computadora la interfaz se muestra dentro de un marco de teléfono. En un celular ocupa toda la pantalla. "
        "Ese servidor de desarrollo, y el build de producción (npm run build y npm run preview), es el equivalente ejecutable para probar la aplicación.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 8
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Modelo de una tarea")
    y -= 18
    y = wrap(
        c,
        "Cada tarea guarda un identificador, el nombre, la descripción, el tipo (trabajo, casa o negocios), "
        "el estado de completada y la fecha de registro. La primera visita carga cinco tareas de ejemplo "
        "para que el resumen no aparezca vacío. Si se borran todas, la lista queda vacía: no se vuelven a insertar solas.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    footer(c, 2)
    c.showPage()


def wire_pair(c, page, title, left, right, left_notes, right_notes):
    band(c, title)
    col_w = 2.55 * inch
    gap = 0.35 * inch
    left_x = MARGIN
    right_x = MARGIN + col_w + gap
    top = PAGE_H - 1.05 * inch
    img_h = 4.55 * inch
    draw_image(c, left[0], left_x, top - img_h, col_w, img_h)
    draw_image(c, right[0], right_x, top - img_h, col_w, img_h)
    y = top - img_h - 16
    c.setFont(FONT_B, 11)
    c.setFillColorRGB(*DARK)
    c.drawString(left_x, y, left[1])
    c.drawString(right_x, y, right[1])
    y -= 16
    y_left = y
    y_right = y
    for note in left_notes:
        y_left = wrap(c, note, left_x, y_left, col_w, size=9, leading=12)
        y_left -= 3
    for note in right_notes:
        y_right = wrap(c, note, right_x, y_right, col_w, size=9, leading=12)
        y_right -= 3
    footer(c, page)
    c.showPage()


def ux_page(c):
    band(c, "3. Experiencia de usuario")
    y = PAGE_H - 1.1 * inch
    c.setFillColorRGB(*DARK)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Recorrido")
    y -= 18
    steps = [
        "La persona abre la aplicación y aterriza en Inicio. Ahí decide si tiene trabajo pendiente o si quiere registrar algo nuevo, sin recorrer toda la lista.",
        "Las dos tarjetas del resumen son accesos directos: Pendientes abre la lista filtrada; Completadas abre el historial.",
        "Agregar pide solo tres datos. El tipo se elige con tres botones visibles, no con un menú escondido. Si falta el nombre o la descripción, el formulario lo indica y no guarda nada.",
        "Al guardar, la app abre el detalle de esa tarea para confirmar qué quedó registrado. La tarea entra como pendiente y el contador de Inicio sube.",
        "En la lista, la casilla de la izquierda completa o reabre la tarea. El basurero pide confirmación antes de borrarla. El centro de la tarjeta abre el detalle.",
        "El detalle repite nombre, descripción, tipo y estado, y ofrece las mismas dos acciones: cambiar el estado o eliminar. Volver regresa a la lista del estado en el que estaba la tarea.",
        "La barra inferior (Inicio, Lista, Agregar) está en todas las pantallas, así que no hay que deshacer el camino para cambiar de sección.",
        "Los colores separan el tipo: verde para trabajo, ámbar para casa y azul para negocios. Una tarea completada se tacha y pasa al filtro Completadas.",
    ]
    for index, step in enumerate(steps, start=1):
        c.setFont(FONT_B, 10)
        c.setFillColorRGB(*PRIMARY)
        c.drawString(MARGIN, y, f"{index}.")
        y = wrap(c, step, MARGIN + 18, y, PAGE_W - 2 * MARGIN - 18)
        y -= 7
    y -= 4
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Decisiones de la interfaz")
    y -= 16
    y = wrap(
        c,
        "No hay pantalla de edición: el enunciado pide consultar el detalle, no modificar el texto. "
        "Eliminar siempre confirma, porque es la única acción que no se puede deshacer. "
        "Los datos permanecen en este navegador al recargar. Para ver otra vez las tareas de ejemplo basta abrir una ventana privada o borrar la clave tarealista-08001620 en el almacenamiento local.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    footer(c, 5)
    c.showPage()


def shot_pair(c, page, title, left_path, left_cap, right_path, right_cap):
    band(c, title)
    col_w = 3.15 * inch
    gap = 0.4 * inch
    top = PAGE_H - 1.05 * inch
    img_h = 5.7 * inch
    left_x = MARGIN
    right_x = MARGIN + col_w + gap
    draw_image(c, left_path, left_x, top - img_h, col_w, img_h)
    draw_image(c, right_path, right_x, top - img_h, col_w, img_h)
    y = 0.85 * inch
    c.setFont(FONT, 9)
    c.setFillColorRGB(*DARK)
    wrap(c, left_cap, left_x, y + 28, col_w, size=9, leading=12)
    wrap(c, right_cap, right_x, y + 28, col_w, size=9, leading=12)
    footer(c, page)
    c.showPage()


def procedure(c):
    band(c, "5. Procedimiento para probar la aplicación")
    y = PAGE_H - 1.1 * inch
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Requisitos")
    y -= 16
    y = wrap(
        c,
        "Node.js 18 o superior y npm. Conexión a internet solo para la instalación de dependencias. Después la app funciona sin red.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 8
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Puesta en marcha")
    y -= 16
    commands = [
        "git clone " + REPO + ".git",
        "cd TareaLista-Proyecto-Final/tarealista",
        "npm install",
        "npm run dev",
    ]
    for command in commands:
        c.setFillColorRGB(0.93, 0.95, 0.94)
        c.roundRect(MARGIN, y - 6, PAGE_W - 2 * MARGIN, 18, 4, fill=1, stroke=0)
        c.setFillColorRGB(*DARK)
        c.setFont(FONT, 10)
        c.drawString(MARGIN + 8, y, command)
        y -= 22
    y -= 4
    y = wrap(
        c,
        "Abrir la dirección que imprime Vite, por defecto http://127.0.0.1:5173/ . "
        "En la computadora conviene una ventana angosta o el modo dispositivo del navegador. "
        "Para verla en un teléfono de la misma red: npm run dev -- --host y abrir la URL de Network.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 6
    y = wrap(
        c,
        "Versión de producción, el equivalente al ejecutable: npm run build y después npm run preview.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 10
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Guion de prueba")
    y -= 16
    tests = [
        "Inicio. Deben verse 3 pendientes y 2 completadas, una tarea de cada tipo, y el nombre con el carné debajo del título.",
        "Pulsar la tarjeta Pendientes. La lista muestra solo las tres tareas por hacer: informe, víveres y cliente.",
        "Pulsar la casilla de «Entregar informe semanal». La tarea sale de Pendientes. En Inicio el resumen pasa a 2 y 3.",
        "Abrir Completadas. La tarea marcada aparece con palomita y el título tachado, junto con las dos que ya venían hechas.",
        "Pulsar el nombre de una tarea. El detalle muestra nombre, descripción, tipo, estado y fecha.",
        "En Agregar, pulsar Guardar sin escribir. Aparecen los avisos de nombre y descripción, y no se crea nada.",
        "Escribir un nombre, una descripción y elegir Negocios. Guardar. Se abre el detalle de esa tarea, en estado Pendiente.",
        "Eliminar esa tarea. El diálogo pide confirmación. Al aceptar, vuelve a la lista y la tarea ya no está.",
        "Recargar el navegador. Los cambios (completadas y borradas) siguen ahí. Cancelar en el diálogo de eliminar deja la tarea intacta.",
    ]
    for index, step in enumerate(tests, start=1):
        if y < 0.9 * inch:
            footer(c, 8)
            c.showPage()
            band(c, "5. Procedimiento para probar la aplicación")
            y = PAGE_H - 1.1 * inch
        c.setFont(FONT_B, 10)
        c.setFillColorRGB(*PRIMARY)
        c.drawString(MARGIN, y, f"{index}.")
        y = wrap(c, step, MARGIN + 18, y, PAGE_W - 2 * MARGIN - 18)
        y -= 6
    y -= 6
    if y < 1.3 * inch:
        footer(c, 8)
        c.showPage()
        band(c, "5. Procedimiento para probar la aplicación")
        y = PAGE_H - 1.1 * inch
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Resultado esperado")
    y -= 16
    wrap(
        c,
        "Si los nueve pasos se cumplen, la aplicación cubre el resumen, el alta con tipo, la lista con completar y eliminar, y el detalle. Los datos sobreviven a una recarga porque viven en localStorage.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    footer(c, 9)
    c.showPage()


def build_pdf():
    c = canvas.Canvas(str(OUT), pagesize=letter)
    c.setTitle("TareaLista — Proyecto final 08001620")
    c.setAuthor("Otto Rafael Hernandez Mendia")
    cover(c)
    repo_page(c)
    wire_pair(
        c,
        3,
        "2. Wireframes",
        (WF / "01_inicio.png", "Inicio"),
        (WF / "02_agregar.png", "Agregar"),
        [
            "Resumen de pendientes y completadas.",
            "Conteo por tipo: trabajo, casa y negocios.",
            "Acceso a agregar y a las tareas recientes.",
        ],
        [
            "Nombre y descripción, ambos obligatorios.",
            "Tipo en tres opciones visibles.",
            "Guardar crea la tarea como pendiente.",
        ],
    )
    wire_pair(
        c,
        4,
        "2. Wireframes",
        (WF / "03_lista.png", "Lista"),
        (WF / "04_detalle.png", "Detalle"),
        [
            "Filtro Pendientes / Completadas.",
            "Casilla para completar. Basurero para eliminar, con confirmación.",
            "El cuerpo de la tarjeta abre el detalle.",
        ],
        [
            "Nombre, descripción, tipo y estado.",
            "Fecha de registro.",
            "Acciones: completar o eliminar.",
        ],
    )
    ux_page(c)
    shot_pair(
        c,
        6,
        "4. Aplicación en funcionamiento",
        SCREENS / "01_inicio.png",
        "Inicio con el resumen: 3 pendientes, 2 completadas y una de cada tipo.",
        SCREENS / "02_agregar.png",
        "Alta de tarea. Trabajo queda seleccionado hasta que se elige otro tipo.",
    )
    shot_pair(
        c,
        7,
        "4. Aplicación en funcionamiento",
        SCREENS / "03_lista.png",
        "Lista de pendientes. Cada tarjeta se puede completar, abrir o eliminar.",
        SCREENS / "04_detalle.png",
        "Detalle de «Entregar informe semanal»: tipo Trabajo y estado Pendiente.",
    )
    shot_pair(
        c,
        8,
        "4. Aplicación en funcionamiento",
        SCREENS / "05_completadas.png",
        "Filtro Completadas, con la palomita y el título tachado.",
        SCREENS / "03_lista.png",
        "Lista de pendientes, para contrastarla con el filtro de completadas.",
    )
    procedure(c)
    c.save()
    print(OUT)


if __name__ == "__main__":
    build_wireframes()
    build_pdf()
