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
SCREENS = ROOT / "docs" / "android"
WIRE_PDF = ROOT / "docs" / "Wireframes_TareaLista_08001620.pdf"
OUT = ROOT / "docs" / "Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf"
REPO = "https://github.com/Ottogt/TareaLista-Proyecto-Final"
FIGMA = "https://www.figma.com/design/BKd7mJz5UCq2Vg1o2gwYQg/Untitled"

WF.mkdir(parents=True, exist_ok=True)
OUT.parent.mkdir(parents=True, exist_ok=True)

NAVY = "#0b2438"
GREEN = "#22a84a"
GREEN_DARK = "#17853a"
BG = "#f4f6f8"
WHITE = "#ffffff"
INK = "#1c2430"
MUTED = "#8b93a1"
LINE = "#e6ebf1"
SAND = "#fff1df"
SAGE = "#e5f7eb"
ROSE = "#fdecec"
AMBER = "#c56a12"
ROSE_INK = "#d64545"

W, H = 390, 844


def load_font(size, bold=False):
    path = (
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if bold
        else "/System/Library/Fonts/Supplemental/Arial.ttf"
    )
    return ImageFont.truetype(path, size)


def center(draw, text, y, font, fill, width=W):
    box = draw.textbbox((0, 0), text, font=font)
    x = (width - (box[2] - box[0])) / 2
    draw.text((x, y), text, font=font, fill=fill)


def center_in(draw, text, x0, x1, y, font, fill):
    box = draw.textbbox((0, 0), text, font=font)
    x = x0 + ((x1 - x0) - (box[2] - box[0])) / 2
    draw.text((x, y), text, font=font, fill=fill)


def header(draw, title, back=False):
    draw.rectangle((0, 0, W, 64), fill=NAVY)
    if back:
        draw.text((16, 16), "<", font=load_font(22, True), fill=WHITE)
    center(draw, title, 20, load_font(18, True), WHITE)


def tabs(draw, active):
    draw.rectangle((0, H - 72, W, H), fill=WHITE)
    draw.line((0, H - 72, W, H - 72), fill=LINE, width=2)
    items = [("Inicio", 42), ("Tareas", 112), ("Agenda", 278), ("Perfil", 348)]
    for label, x in items:
        color = GREEN if label == active else MUTED
        draw.rounded_rectangle((x - 10, H - 58, x + 10, H - 40), 3, outline=color, width=2)
        box = draw.textbbox((0, 0), label, font=load_font(11, True))
        draw.text((x - (box[2] - box[0]) / 2, H - 34), label, font=load_font(11, True), fill=color)
    draw.ellipse((171, H - 96, 219, H - 48), fill=GREEN)
    center(draw, "+", H - 86, load_font(26, True), WHITE)


def card(draw, box, fill=WHITE):
    draw.rounded_rectangle(box, 16, fill=fill)


def task_row(draw, y, name, meta, badge, badge_bg, badge_ink, done=False):
    card(draw, (16, y, W - 16, y + 64))
    if done:
        draw.rounded_rectangle((28, y + 18, 50, y + 40), 6, fill=GREEN)
        draw.text((33, y + 18), "v", font=load_font(14, True), fill=WHITE)
    else:
        draw.rounded_rectangle((28, y + 18, 50, y + 40), 6, outline="#c5ced8", width=2)
    name_fill = MUTED if done else INK
    draw.text((60, y + 12), name, font=load_font(15, True), fill=name_fill)
    draw.text((60, y + 34), meta, font=load_font(12), fill=MUTED)
    box = draw.textbbox((0, 0), badge, font=load_font(11, True))
    bw = box[2] - box[0] + 16
    draw.rounded_rectangle((W - 28 - bw, y + 20, W - 28, y + 42), 10, fill=badge_bg)
    draw.text((W - 20 - bw, y + 22), badge, font=load_font(11, True), fill=badge_ink)


def wire_inicio():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    header(draw, "TareaLista")
    draw.ellipse((16, 16, 40, 40), fill=GREEN)
    draw.text((22, 18), "v", font=load_font(14, True), fill=WHITE)
    draw.text((16, 80), "¡Hola, Otto!", font=load_font(26, True), fill=INK)
    draw.text((16, 114), "Aquí tienes tu resumen de hoy.", font=load_font(14), fill=MUTED)
    draw.ellipse((20, 156, 92, 228), outline="#e5e9ef", width=8)
    draw.arc((20, 156, 92, 228), start=200, end=20, fill=GREEN, width=8)
    center_in(draw, "40%", 20, 92, 180, load_font(16, True), GREEN_DARK)
    draw.text((108, 168), "Progreso de hoy", font=load_font(16, True), fill=INK)
    draw.text((108, 192), "2 de 5 tareas completadas", font=load_font(13), fill=MUTED)
    stats = [("2", "Completadas"), ("3", "Pendientes"), ("5", "En total")]
    for index, (value, name) in enumerate(stats):
        x = 16 + index * 124
        card(draw, (x, 248, x + 114, 332))
        draw.text((x + 12, 262), value, font=load_font(22, True), fill=INK)
        draw.text((x + 12, 294), name, font=load_font(12), fill=MUTED)
    draw.text((16, 352), "Mis tareas de hoy", font=load_font(16, True), fill=INK)
    draw.text((300, 354), "Ver todas", font=load_font(13, True), fill=GREEN_DARK)
    rows = [
        ("Entregar informe semanal", "Trabajo · 4 de diciembre", "Trabajo", SAGE, GREEN_DARK),
        ("Comprar víveres", "Casa · 5 de diciembre", "Casa", SAND, AMBER),
        ("Llamar al cliente norte", "Negocios · 5 de diciembre", "Negocios", ROSE, ROSE_INK),
    ]
    for index, row in enumerate(rows):
        task_row(draw, 384 + index * 74, *row)
    tabs(draw, "Inicio")
    img.save(WF / "01_inicio.png")


def wire_tareas():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    header(draw, "Mis tareas", back=True)
    draw.ellipse((348, 20, 372, 44), outline=WHITE, width=2)
    chips = [("Todas", False), ("Pendientes", True), ("Completadas", False)]
    x = 16
    for name, selected in chips:
        box = draw.textbbox((0, 0), name, font=load_font(13, True))
        width = box[2] - box[0] + 28
        draw.rounded_rectangle((x, 80, x + width, 112), 16, fill=GREEN if selected else WHITE)
        draw.text((x + 14, 88), name, font=load_font(13, True), fill=WHITE if selected else MUTED)
        x += width + 8
    rows = [
        ("Entregar informe semanal", "Trabajo · 4 de diciembre", "Trabajo", SAGE, GREEN_DARK),
        ("Comprar víveres", "Casa · 5 de diciembre", "Casa", SAND, AMBER),
        ("Llamar al cliente norte", "Negocios · 5 de diciembre", "Negocios", ROSE, ROSE_INK),
    ]
    for index, row in enumerate(rows):
        task_row(draw, 132 + index * 76, *row)
    tabs(draw, "Tareas")
    img.save(WF / "02_tareas.png")


def wire_agregar():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    header(draw, "Nueva tarea", back=True)
    draw.text((16, 84), "Nombre *", font=load_font(14, True), fill=INK)
    draw.rounded_rectangle((16, 108, W - 16, 156), 12, fill=WHITE, outline=LINE, width=2)
    draw.text((28, 122), "Definir alcances del proyecto", font=load_font(14), fill="#a0a8b4")
    draw.text((16, 172), "Descripción", font=load_font(14, True), fill=INK)
    draw.rounded_rectangle((16, 196, W - 16, 300), 12, fill=WHITE, outline=LINE, width=2)
    draw.text((28, 212), "Qué hay que hacer y algún detalle útil", font=load_font(14), fill="#a0a8b4")
    draw.text((16, 316), "Tipo", font=load_font(14, True), fill=INK)
    draw.rounded_rectangle((16, 340, W - 16, 490), 14, fill=WHITE, outline=LINE, width=2)
    tipos = [("Trabajo", True), ("Casa", False), ("Negocios", False)]
    for index, (name, selected) in enumerate(tipos):
        y = 352 + index * 46
        draw.text((32, y), name, font=load_font(15, True), fill=INK)
        label = "Elegido" if selected else "Elegir"
        color = GREEN_DARK if selected else MUTED
        box = draw.textbbox((0, 0), label, font=load_font(13, True))
        draw.text((W - 36 - (box[2] - box[0]), y), label, font=load_font(13, True), fill=color)
        if index < 2:
            draw.line((28, y + 34, W - 28, y + 34), fill=LINE, width=1)
    draw.rounded_rectangle((16, 514, W - 16, 566), 14, fill=GREEN)
    center(draw, "Crear tarea", 528, load_font(16, True), WHITE)
    img.save(WF / "03_agregar.png")


def wire_detalle():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    header(draw, "Detalle de tarea", back=True)
    draw.rounded_rectangle((16, 88, 40, 112), 6, outline="#c5ced8", width=2)
    draw.text((50, 82), "Entregar informe semanal", font=load_font(18, True), fill=INK)
    draw.rounded_rectangle((16, 124, 92, 150), 12, fill=SAGE)
    center_in(draw, "Trabajo", 16, 92, 128, load_font(12, True), GREEN_DARK)
    draw.rounded_rectangle((100, 124, 190, 150), 12, fill=SAND)
    center_in(draw, "Pendiente", 100, 190, 128, load_font(12, True), AMBER)
    draw.text((200, 128), "4 de diciembre de 2026", font=load_font(12), fill=MUTED)
    draw.text((16, 172), "Descripción", font=load_font(15, True), fill=INK)
    draw.text((16, 198), "Redactar el avance del proyecto y", font=load_font(14), fill=MUTED)
    draw.text((16, 218), "enviarlo al correo del equipo.", font=load_font(14), fill=MUTED)
    draw.rounded_rectangle((16, 260, W - 16, 312), 14, fill=GREEN)
    center(draw, "Marcar como completada", 274, load_font(16, True), WHITE)
    center(draw, "Eliminar tarea", 332, load_font(16, True), ROSE_INK)
    img.save(WF / "04_detalle.png")


def wire_agenda():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    header(draw, "Agenda")
    card(draw, (16, 80, W - 16, 340))
    draw.text((28, 96), "<", font=load_font(18, True), fill=NAVY)
    center_in(draw, "Diciembre 2026", 70, 320, 98, load_font(16, True), INK)
    draw.text((346, 96), ">", font=load_font(18, True), fill=NAVY)
    days = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    for index, day in enumerate(days):
        x = 32 + index * 48
        draw.text((x, 132), day, font=load_font(11, True), fill=MUTED)
    numbers = [1, 2, 3, 4, 5, 6, 7]
    for index, number in enumerate(numbers):
        x = 28 + index * 48
        if number == 5:
            draw.rounded_rectangle((x, 158, x + 28, 186), 8, fill=GREEN)
            draw.text((x + 8, 162), str(number), font=load_font(13, True), fill=WHITE)
        else:
            draw.text((x + 8, 162), str(number), font=load_font(13, True), fill=INK)
            if number in (1, 2, 4):
                draw.line((x + 4, 184, x + 22, 184), fill=GREEN, width=3)
    draw.text((16, 360), "5 de diciembre", font=load_font(16, True), fill=INK)
    task_row(draw, 392, "Comprar víveres", "Casa · 5 de diciembre", "Casa", SAND, AMBER)
    task_row(draw, 466, "Llamar al cliente norte", "Negocios · 5 de diciembre", "Negocios", ROSE, ROSE_INK)
    tabs(draw, "Agenda")
    img.save(WF / "05_agenda.png")


def wire_perfil():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    header(draw, "Perfil")
    draw.ellipse((159, 88, 231, 160), fill=SAGE)
    center_in(draw, "OH", 159, 231, 112, load_font(18, True), GREEN_DARK)
    center(draw, "Otto Rafael Hernandez Mendia", 176, load_font(16, True), INK)
    center(draw, "08001620", 202, load_font(14), MUTED)
    card(draw, (16, 240, W - 16, 456))
    rows = [
        ("Curso", "Aplicaciones Móviles"),
        ("Proyecto", "TareaLista"),
        ("Plataforma", "Android · Capacitor"),
        ("Datos", "En este dispositivo"),
    ]
    for index, (label, value) in enumerate(rows):
        y = 258 + index * 52
        draw.text((32, y), label, font=load_font(14), fill=MUTED)
        box = draw.textbbox((0, 0), value, font=load_font(14, True))
        draw.text((W - 32 - (box[2] - box[0]), y), value, font=load_font(14, True), fill=INK)
        if index < 3:
            draw.line((32, y + 36, W - 32, y + 36), fill=LINE, width=1)
    tabs(draw, "Perfil")
    img.save(WF / "06_perfil.png")


def build_wireframes():
    import fitz

    names = [
        "01_inicio.png",
        "02_tareas.png",
        "03_agregar.png",
        "04_detalle.png",
        "05_agenda.png",
        "06_perfil.png",
    ]
    doc = fitz.open(WIRE_PDF)
    for index, name in enumerate(names):
        pix = doc[index].get_pixmap(matrix=fitz.Matrix(2, 2))
        pix.save(WF / name)


FONT = "Body"
FONT_B = "BodyBold"
pdfmetrics.registerFont(TTFont("Body", "/System/Library/Fonts/Supplemental/Arial.ttf"))
pdfmetrics.registerFont(TTFont("BodyBold", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"))

PAGE_W, PAGE_H = letter
MARGIN = 0.7 * inch
PRIMARY = (0.043, 0.141, 0.220)
DARK = (0.11, 0.14, 0.19)
MUTED_RGB = (0.35, 0.33, 0.30)
PAGE = 1


def footer(c):
    global PAGE
    c.setFillColorRGB(*MUTED_RGB)
    c.setFont(FONT, 8)
    c.drawString(MARGIN, 0.38 * inch, "Otto Rafael Hernandez Mendia  ·  08001620  ·  TareaLista")
    c.drawRightString(PAGE_W - MARGIN, 0.38 * inch, str(PAGE))
    c.showPage()
    PAGE += 1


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


def cover(c):
    c.setFillColorRGB(0.957, 0.965, 0.973)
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
    c.drawString(MARGIN, PAGE_H - 1.92 * inch, "Aplicación Android para el manejo de listas de tareas  ·  08001620")

    c.setFillColorRGB(1, 1, 1)
    c.roundRect(MARGIN, 2.85 * inch, PAGE_W - 2 * MARGIN, 3.45 * inch, 12, fill=1, stroke=0)
    c.setFillColorRGB(*DARK)
    c.setFont(FONT_B, 13)
    c.drawString(MARGIN + 16, 5.95 * inch, "Datos del estudiante")
    rows = [
        ("Estudiante", "Otto Rafael Hernandez Mendia"),
        ("Carné", "08001620"),
        ("Proyecto", "To-do-list App  ·  Proyecto final"),
        ("Plataforma", "Android  ·  React, Vite y Capacitor"),
        ("Repositorio", "github.com/Ottogt/TareaLista-Proyecto-Final"),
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
        y -= 0.36 * inch

    c.setFillColorRGB(*PRIMARY)
    c.roundRect(MARGIN, 0.7 * inch, PAGE_W - 2 * MARGIN, 1.9 * inch, 12, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN + 16, 2.22 * inch, "Contenido")
    c.setFont(FONT, 10)
    items = [
        "1. Repositorio, Figma y alcance de la aplicación",
        "2. Wireframes de las seis pantallas",
        "3. Experiencia de usuario",
        "4. Capturas de la aplicación en funcionamiento",
        "5. Procedimiento para instalarla y probarla",
    ]
    y = 1.94 * inch
    for item in items:
        c.drawString(MARGIN + 16, y, item)
        y -= 0.24 * inch
    footer(c)


def repo_page(c):
    band(c, "1. Repositorio y alcance")
    y = PAGE_H - 1.05 * inch
    c.setFillColorRGB(*DARK)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Repositorio")
    y -= 16
    y = wrap(
        c,
        "El código fuente, el APK de depuración, este documento y las instrucciones de ejecución están en un repositorio público:",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 2
    c.setFillColorRGB(*PRIMARY)
    c.setFont(FONT_B, 10)
    c.drawString(MARGIN, y, REPO)
    y -= 18
    c.setFillColorRGB(*DARK)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Wireframes")
    y -= 16
    y = wrap(
        c,
        "Los wireframes de baja fidelidad están en Figma y también se reproducen en las páginas siguientes:",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 2
    c.setFillColorRGB(*PRIMARY)
    c.setFont(FONT_B, 9)
    c.drawString(MARGIN, y, FIGMA)
    y -= 20
    c.setFillColorRGB(*DARK)
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Qué cubre respecto al enunciado")
    y -= 16
    y = bullet_block(
        c,
        [
            "Inicio: saludo, anillo de progreso y resumen de completadas, pendientes y total. Las tarjetas abren la lista ya filtrada.",
            "Agregar: formulario con nombre, descripción y tipo (trabajo, casa o negocios). El botón central de la barra abre esta pantalla.",
            "Lista: filtros Todas, Pendientes y Completadas, búsqueda por nombre o descripción, y casilla para completar. Al tocar el nombre se abre el detalle.",
            "Detalle: nombre, descripción, tipo, estado y fecha. Desde aquí se completa o se elimina, siempre con confirmación al borrar.",
            "Agenda y Perfil: el calendario agrupa las tareas por día de registro, y el perfil muestra los datos del estudiante.",
        ],
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 6
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Tecnología")
    y -= 16
    y = wrap(
        c,
        "La interfaz es una aplicación web móvil en React y Vite, empaquetada para Android con Capacitor 8. "
        "El enrutado usa HashRouter para funcionar dentro del WebView. Los datos se guardan en el almacenamiento local del dispositivo, "
        "con la clave tarealista-08001620, así que no hace falta un servidor ni una cuenta. "
        "El APK de depuración está en entregables/TareaLista_08001620.apk.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 6
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Modelo de una tarea")
    y -= 16
    wrap(
        c,
        "Cada tarea guarda un identificador, el nombre, la descripción, el tipo (trabajo, casa o negocios), "
        "el estado de completada y la fecha de registro. La primera visita carga cinco tareas de ejemplo. "
        "Si se borran todas, la lista queda vacía: no se vuelven a insertar solas.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    footer(c)


def wire_pair(c, title, left, right, left_notes, right_notes):
    band(c, title)
    col_w = 2.55 * inch
    gap = 0.35 * inch
    left_x = MARGIN
    right_x = MARGIN + col_w + gap
    top = PAGE_H - 1.02 * inch
    img_h = 4.35 * inch
    draw_image(c, left[0], left_x, top - img_h, col_w, img_h)
    draw_image(c, right[0], right_x, top - img_h, col_w, img_h)
    y = top - img_h - 14
    c.setFont(FONT_B, 11)
    c.setFillColorRGB(*DARK)
    c.drawString(left_x, y, left[1])
    c.drawString(right_x, y, right[1])
    y -= 14
    y_left = y
    y_right = y
    for note in left_notes:
        y_left = wrap(c, note, left_x, y_left, col_w, size=9, leading=12)
        y_left -= 2
    for note in right_notes:
        y_right = wrap(c, note, right_x, y_right, col_w, size=9, leading=12)
        y_right -= 2
    footer(c)


def ux_page(c):
    band(c, "3. Experiencia de usuario")
    y = PAGE_H - 1.05 * inch
    steps = [
        "La persona abre la aplicación y aterriza en Inicio. El anillo dice de un vistazo cuánto del día ya está hecho, sin recorrer toda la lista.",
        "Las tres tarjetas son accesos directos: Completadas, Pendientes y En total abren la lista con ese filtro.",
        "El botón verde del centro abre Nueva tarea desde cualquier sección. Pide nombre, descripción y tipo. Si falta el nombre o la descripción, lo indica y no guarda nada.",
        "Al crear la tarea, la app abre su detalle para confirmar qué quedó registrado. Entra como pendiente y el progreso de Inicio sube.",
        "En la lista, la casilla completa o reabre la tarea. El nombre abre el detalle. La lupa filtra por nombre o descripción.",
        "El detalle repite nombre, descripción, tipo, estado y fecha. Eliminar pide confirmación, porque es la única acción que no se puede deshacer.",
        "Agenda muestra el mes y marca los días con tareas. Al elegir un día se ven las que se registraron ese día.",
        "Perfil deja a la vista el nombre, el carné, el curso y que los datos viven en el dispositivo.",
    ]
    for index, step in enumerate(steps, start=1):
        c.setFont(FONT_B, 10)
        c.setFillColorRGB(*PRIMARY)
        c.drawString(MARGIN, y, f"{index}.")
        y = wrap(c, step, MARGIN + 18, y, PAGE_W - 2 * MARGIN - 18, size=10, leading=13)
        y -= 6
    y -= 2
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Decisiones de la interfaz")
    y -= 16
    wrap(
        c,
        "No hay pantalla de edición: el enunciado pide consultar el detalle, no modificar el texto. "
        "Los colores separan el tipo: verde para trabajo, ámbar para casa y rojo para negocios. "
        "Una tarea completada se tacha y pasa al filtro Completadas. "
        "La barra inferior (Inicio, Tareas, agregar, Agenda y Perfil) está en las pantallas principales. "
        "Nueva tarea y Detalle ocultan la barra para que la acción de esa pantalla quede sola. "
        "Los datos permanecen al cerrar la app. Para volver a ver las tareas de ejemplo basta borrar los datos de la aplicación o la clave tarealista-08001620.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    footer(c)


def shot_pair(c, title, left_path, left_cap, right_path, right_cap):
    band(c, title)
    col_w = 3.15 * inch
    gap = 0.28 * inch
    top = PAGE_H - 1.0 * inch
    img_h = 5.55 * inch
    left_x = MARGIN
    right_x = MARGIN + col_w + gap
    draw_image(c, left_path, left_x, top - img_h, col_w, img_h)
    draw_image(c, right_path, right_x, top - img_h, col_w, img_h)
    y = 0.72 * inch
    c.setFillColorRGB(*DARK)
    wrap(c, left_cap, left_x, y + 22, col_w, size=8, leading=10)
    wrap(c, right_cap, right_x, y + 22, col_w, size=8, leading=10)
    footer(c)


def command_line(c, y, command):
    c.setFillColorRGB(0.93, 0.95, 0.94)
    c.roundRect(MARGIN, y - 6, PAGE_W - 2 * MARGIN, 18, 4, fill=1, stroke=0)
    c.setFillColorRGB(*DARK)
    c.setFont(FONT, 9)
    c.drawString(MARGIN + 8, y, command)
    return y - 22


def procedure(c):
    band(c, "5. Procedimiento para probar la aplicación")
    y = PAGE_H - 1.05 * inch
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "En el navegador")
    y -= 16
    y = wrap(
        c,
        "Hace falta Node.js 18 o superior. La red solo se usa para instalar dependencias. Después la app funciona sin conexión.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 6
    for command in [
        "git clone " + REPO + ".git",
        "cd TareaLista-Proyecto-Final/tarealista",
        "npm install",
        "npm run dev",
    ]:
        y = command_line(c, y, command)
    y -= 2
    y = wrap(
        c,
        "Abrir la dirección que imprime Vite, por defecto http://127.0.0.1:5173/ . En la computadora la interfaz queda dentro de un marco de teléfono. En un celular de la misma red: npm run dev -- --host.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 8
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "APK de Android")
    y -= 16
    y = wrap(
        c,
        "El instalable ya está en entregables/TareaLista_08001620.apk. Se copia al teléfono y se abre, o se instala con adb install. "
        "Para generarlo de nuevo hace falta JDK 21 y el Android SDK:",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 6
    for command in [
        'export JAVA_HOME="$HOME/.local/jdks/jdk-21.0.13.1+2/Contents/Home"',
        'export ANDROID_HOME="$HOME/Library/Android/sdk"',
        "npm run android:apk",
    ]:
        y = command_line(c, y, command)
    y -= 2
    y = wrap(
        c,
        "El APK nuevo queda en tarealista/android/app/build/outputs/apk/debug/app-debug.apk. En Android Studio: npx cap open android.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 8
    c.setFont(FONT_B, 12)
    c.drawString(MARGIN, y, "Prueba hecha en Android")
    y -= 16
    y = wrap(
        c,
        "El 6 de diciembre de 2026 se instaló entregables/TareaLista_08001620.apk en el emulador Medium Phone, API 37, arm64. "
        "Inicio mostró el saludo a Otto, el anillo al 40 %, 2 completadas, 3 pendientes y 5 en total. "
        "Se abrió el detalle de «Entregar informe semanal» (Trabajo, Pendiente). "
        "Crear tarea sin datos mostró los avisos y no guardó nada. "
        "Luego se creó «Revisar contrato», tipo Negocios, con fecha 6 de diciembre de 2026. "
        "Se marcó completada y se eliminó con el diálogo de confirmación. "
        "La lista de pendientes volvió a las tres tareas de ejemplo y el resumen de Inicio quedó otra vez en 2, 3 y 5. "
        "Agenda abrió diciembre de 2026 y Perfil mostró el nombre y el carné 08001620. "
        "Las capturas de esa corrida están en docs/android.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    y -= 8
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Guion de prueba")
    y -= 16
    tests = [
        "Inicio. Saludo a Otto, anillo al 40 %, 2 completadas, 3 pendientes y 5 en total. Abajo, las tres tareas por hacer.",
        "Pulsar la tarjeta Pendientes. La lista muestra solo el informe, los víveres y el cliente. El filtro Pendientes queda marcado.",
        "Pulsar la casilla de «Entregar informe semanal». Sale de Pendientes. En Inicio el anillo pasa a 60 %: 3 completadas y 2 pendientes.",
        "Abrir Completadas. La tarea marcada aparece con palomita y el título tachado, junto con las dos que ya venían hechas.",
        "Pulsar el nombre de una tarea. El detalle muestra nombre, descripción, tipo, estado y fecha.",
        "En Nueva tarea, pulsar Crear tarea sin escribir. Aparecen los avisos de nombre y descripción, y no se crea nada.",
        "Escribir un nombre, una descripción y elegir Negocios. Crear tarea. Se abre el detalle de esa tarea, en estado Pendiente.",
        "Eliminar esa tarea. El diálogo pide confirmación. Al aceptar, vuelve a la lista y la tarea ya no está. Cancelar la deja intacta.",
        "Abrir la lupa y escribir «cliente». Solo queda «Llamar al cliente norte».",
        "En Agenda, diciembre de 2026 marca los días 1, 2, 4 y 5. El día 5 muestra los víveres y la llamada al cliente.",
        "Perfil muestra el nombre, el carné 08001620, el curso y que los datos están en el dispositivo.",
        "Cerrar y volver a abrir la app. Los cambios de completadas y borradas siguen ahí.",
    ]
    for index, step in enumerate(tests, start=1):
        if y < 0.85 * inch:
            footer(c)
            band(c, "5. Procedimiento para probar la aplicación")
            y = PAGE_H - 1.05 * inch
        c.setFont(FONT_B, 10)
        c.setFillColorRGB(*PRIMARY)
        c.drawString(MARGIN, y, f"{index}.")
        y = wrap(c, step, MARGIN + 18, y, PAGE_W - 2 * MARGIN - 18, size=10, leading=13)
        y -= 5
    y -= 4
    if y < 1.15 * inch:
        footer(c)
        band(c, "5. Procedimiento para probar la aplicación")
        y = PAGE_H - 1.05 * inch
    c.setFont(FONT_B, 12)
    c.setFillColorRGB(*DARK)
    c.drawString(MARGIN, y, "Resultado esperado")
    y -= 16
    wrap(
        c,
        "Si los doce pasos se cumplen, la aplicación cubre el resumen, el alta con tipo, la lista con filtros, búsqueda, completar y eliminar, el detalle, la agenda y el perfil. Los datos sobreviven al cerrar la app porque viven en el almacenamiento local.",
        MARGIN,
        y,
        PAGE_W - 2 * MARGIN,
    )
    footer(c)


def build_pdf():
    c = canvas.Canvas(str(OUT), pagesize=letter)
    c.setTitle("TareaLista — Proyecto final 08001620")
    c.setAuthor("Otto Rafael Hernandez Mendia")
    cover(c)
    repo_page(c)
    wire_pair(
        c,
        "2. Wireframes",
        (WF / "01_inicio.png", "Inicio"),
        (WF / "02_tareas.png", "Mis tareas"),
        [
            "Anillo de progreso y tres accesos al resumen.",
            "Las tareas de hoy, con tipo y fecha.",
            "La barra inferior y el botón central de agregar.",
        ],
        [
            "Filtros Todas, Pendientes y Completadas.",
            "Casilla para completar. El nombre abre el detalle.",
            "La lupa busca por nombre o descripción.",
        ],
    )
    wire_pair(
        c,
        "2. Wireframes",
        (WF / "03_agregar.png", "Nueva tarea"),
        (WF / "04_detalle.png", "Detalle"),
        [
            "Nombre y descripción. El nombre es obligatorio.",
            "Tipo en tres filas: trabajo, casa o negocios.",
            "Crear tarea la deja pendiente y abre su detalle.",
        ],
        [
            "Nombre, descripción, tipo, estado y fecha.",
            "Marcar como completada o volver a pendiente.",
            "Eliminar pide confirmación.",
        ],
    )
    wire_pair(
        c,
        "2. Wireframes",
        (WF / "05_agenda.png", "Agenda"),
        (WF / "06_perfil.png", "Perfil"),
        [
            "Mes con los días que tienen tareas marcados.",
            "Al elegir un día se listan las de esa fecha.",
            "La misma fila abre el detalle o completa la tarea.",
        ],
        [
            "Nombre y carné del estudiante.",
            "Curso, proyecto y plataforma Android.",
            "Los datos permanecen en el dispositivo.",
        ],
    )
    ux_page(c)
    shot_pair(
        c,
        "4. Prueba en el emulador Android",
        SCREENS / "01_inicio.png",
        "Inicio en el emulador: 40 %, 2 completadas, 3 pendientes y 5 en total.",
        SCREENS / "03_tareas.png",
        "Mis tareas, filtro Pendientes, con tipo Trabajo, Casa y Negocios.",
    )
    shot_pair(
        c,
        "4. Prueba en el emulador Android",
        SCREENS / "02_detalle.png",
        "Detalle de «Entregar informe semanal»: Trabajo, Pendiente, 4 de diciembre.",
        SCREENS / "05_validacion.png",
        "Crear tarea vacío: pide el nombre y la descripción, y no guarda.",
    )
    shot_pair(
        c,
        "4. Prueba en el emulador Android",
        SCREENS / "06_creada.png",
        "Tarea creada: «Revisar contrato», Negocios, Pendiente, 6 de diciembre de 2026.",
        SCREENS / "07_completada.png",
        "La misma tarea marcada como completada desde el detalle.",
    )
    shot_pair(
        c,
        "4. Prueba en el emulador Android",
        SCREENS / "08_confirmar.png",
        "Eliminar pide confirmación antes de borrar «Revisar contrato».",
        SCREENS / "09_tras_eliminar.png",
        "Después de confirmar, la lista de pendientes vuelve a las tres tareas de ejemplo.",
    )
    shot_pair(
        c,
        "4. Prueba en el emulador Android",
        SCREENS / "10_agenda.png",
        "Agenda de diciembre de 2026. El día 6 queda seleccionado.",
        SCREENS / "11_perfil.png",
        "Perfil: Otto Rafael Hernandez Mendia, carné 08001620, Android con Capacitor.",
    )
    procedure(c)
    c.save()
    print(OUT)


if __name__ == "__main__":
    build_wireframes()
    build_pdf()
