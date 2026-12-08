
from tkinter import *
from datetime import datetime
import csv
import os

from base_datos import (
    obtener_saldos,
    actualizar_ahorros,
    actualizar_saldo,
    registrar_movimiento
)

# -------- ARCHIVO DE METAS --------

ARCHIVO_METAS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "metas_ahorro.csv"
)


def preparar_metas():

    if not os.path.exists(ARCHIVO_METAS):

        with open(ARCHIVO_METAS, "w", newline="", encoding="utf-8") as archivo:

            escritor = csv.writer(archivo)

            escritor.writerow([
                "usuario_id",
                "meta",
                "fecha"
            ])


def obtener_meta(usuario_id):

    preparar_metas()

    with open(ARCHIVO_METAS, "r", newline="", encoding="utf-8") as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:

            if fila["usuario_id"] == str(usuario_id):

                return fila

    return None


def guardar_meta(usuario_id, meta, fecha):

    preparar_metas()

    with open(ARCHIVO_METAS, "r", newline="", encoding="utf-8") as archivo:

        lector = csv.DictReader(archivo)
        metas = list(lector)

    encontrada = False

    for fila in metas:

        if fila["usuario_id"] == str(usuario_id):

            fila["meta"] = str(meta)
            fila["fecha"] = fecha
            encontrada = True

    if not encontrada:

        metas.append({
            "usuario_id": str(usuario_id),
            "meta": str(meta),
            "fecha": fecha
        })

    with open(ARCHIVO_METAS, "w", newline="", encoding="utf-8") as archivo:

        campos = ["usuario_id", "meta", "fecha"]

        escritor = csv.DictWriter(
            archivo,
            fieldnames=campos
        )

        escritor.writeheader()
        escritor.writerows(metas)


# -------- VENTANA DE AHORROS --------

def ventana_nueva_ahorros(nueva, cuenta):

    nueva.destroy()

    ventana = Tk()
    ventana.geometry("500x750")
    ventana.title("AURELIUS BANK")
    ventana.resizable(False, False)
    ventana.configure(bg="#151515")

    dorado = "#D4AF37"
    blanco = "#FFFFFF"
    gris = "#2B2D2F"
    fondo = "#151515"

    usuario_id = cuenta["id"]

    canvas = Canvas(
        ventana,
        width=500,
        height=750,
        bg=fondo,
        highlightthickness=0
    )
    canvas.pack()

    # -------- RECTANGULO REDONDEADO --------

    def rectangulo_redondeado(x1, y1, x2, y2, radio=20, **kwargs):

        puntos = [
            x1+radio, y1, x2-radio, y1,
            x2, y1, x2, y1+radio,
            x2, y2-radio, x2, y2,
            x2-radio, y2, x1+radio, y2,
            x1, y2, x1, y2-radio,
            x1, y1+radio, x1, y1
        ]

        return canvas.create_polygon(
            puntos,
            **kwargs,
            smooth=True
        )

    # -------- ENCABEZADO --------

    canvas.create_text(
        250, 30,
        text="AURELIUS BANK",
        fill=dorado,
        font=("Arial", 14, "bold")
    )

    canvas.create_text(
        250, 75,
        text="Mis ahorros",
        fill=blanco,
        font=("Arial", 24, "bold")
    )

    # -------- TARJETA PRINCIPAL --------

    rectangulo_redondeado(
        35, 110, 465, 290,
        radio=20,
        fill=gris,
        outline=dorado,
        width=2
    )

    canvas.create_text(
        85, 140,
        text="DINERO AHORRADO",
        fill=dorado,
        font=("Arial", 11, "bold"),
        anchor="w"
    )

    texto_saldo = canvas.create_text(
        250, 185,
        text="",
        fill=blanco,
        font=("Arial", 26, "bold")
    )

    canvas.create_text(
        85, 230,
        text="META DE AHORRO",
        fill=dorado,
        font=("Arial", 11, "bold"),
        anchor="w"
    )

    texto_meta = canvas.create_text(
        250, 260,
        text="No definida",
        fill=blanco,
        font=("Arial", 14, "bold")
    )

    # -------- BARRA DE PROGRESO --------

    canvas.create_text(
        250, 320,
        text="PROGRESO",
        fill=blanco,
        font=("Arial", 11, "bold")
    )

    canvas.create_rectangle(
        60, 340, 440, 355,
        fill="#2A2A2A",
        outline=""
    )

    barra = canvas.create_rectangle(
        60, 340, 60, 355,
        fill=dorado,
        outline=""
    )

    texto_progreso = canvas.create_text(
        250, 375,
        text="",
        fill=dorado,
        font=("Arial", 10, "bold")
    )

    # -------- CONFIGURAR META --------

    canvas.create_text(
        250, 410,
        text="CONFIGURAR META DE AHORRO",
        fill=dorado,
        font=("Arial", 11, "bold")
    )

    canvas.create_text(
        80, 440,
        text="¿Cuánto planeas ahorrar?",
        fill=blanco,
        font=("Arial", 10),
        anchor="w"
    )

    entrada_meta = Entry(
        ventana,
        font=("Arial", 12),
        bg=gris,
        fg=blanco,
        insertbackground=blanco,
        bd=0,
        justify="center"
    )

    canvas.create_window(
        250, 465,
        window=entrada_meta,
        width=340,
        height=28
    )

    canvas.create_text(
        80, 500,
        text="¿Hasta qué fecha? (dd/mm/aaaa)",
        fill=blanco,
        font=("Arial", 10),
        anchor="w"
    )

    entrada_fecha = Entry(
        ventana,
        font=("Arial", 12),
        bg=gris,
        fg=blanco,
        insertbackground=blanco,
        bd=0,
        justify="center"
    )

    canvas.create_window(
        250, 525,
        window=entrada_fecha,
        width=340,
        height=28
    )

    # -------- MENSAJE --------

    mensaje = canvas.create_text(
        250, 560,
        text="",
        fill=blanco,
        font=("Arial", 9)
    )

    # -------- ACTUALIZAR --------

    def actualizar():

        saldos = obtener_saldos(usuario_id)

        if saldos is None:
            saldo_ahorros = 0
        else:
            saldo_ahorros = saldos["ahorros"]

        meta_guardada = obtener_meta(usuario_id)

        canvas.itemconfig(
            texto_saldo,
            text=f"${saldo_ahorros:,.0f}".replace(",", ".")
        )

        if meta_guardada:

            meta = float(meta_guardada["meta"])

            canvas.itemconfig(
                texto_meta,
                text=f"${meta:,.0f}".replace(",", ".")
            )

            if meta > 0:

                porcentaje = (saldo_ahorros / meta) * 100

                porcentaje_barra = min(porcentaje, 100)

                canvas.coords(
                    barra,
                    60, 340,
                    60 + (380 * porcentaje_barra / 100),
                    355
                )

                canvas.itemconfig(
                    texto_progreso,
                    text=f"{round(porcentaje, 1)}% completado"
                )

        else:

            canvas.itemconfig(
                texto_meta,
                text="No definida"
            )

            canvas.coords(
                barra,
                60, 340, 60, 355
            )

            canvas.itemconfig(
                texto_progreso,
                text="Define una meta"
            )

    # -------- GUARDAR META --------

    def guardar_meta_actual():

        try:

            meta = float(entrada_meta.get())
            fecha = entrada_fecha.get().strip()

            if meta <= 0:
                raise ValueError

            datetime.strptime(fecha, "%d/%m/%Y")

            guardar_meta(
                usuario_id,
                meta,
                fecha
            )

            canvas.itemconfig(
                mensaje,
                text="Plan de ahorro guardado correctamente",
                fill=dorado
            )

            actualizar()

        except ValueError:

            canvas.itemconfig(
                mensaje,
                text="Ingresa una meta y fecha válidas",
                fill="#FF5555"
            )

    # -------- CARGAR META GUARDADA --------

    meta_anterior = obtener_meta(usuario_id)

    if meta_anterior:

        entrada_meta.insert(
            0,
            meta_anterior["meta"]
        )

        entrada_fecha.insert(
            0,
            meta_anterior["fecha"]
        )

    # -------- BOTON GUARDAR META --------

    id_meta = rectangulo_redondeado(
        150, 575, 350, 610,
        radio=12,
        fill=gris
    )

    texto_meta_btn = canvas.create_text(
        250, 592,
        text="GUARDAR PLAN",
        fill=blanco,
        font=("Arial", 10, "bold")
    )

    canvas.itemconfig(id_meta, tags="btn_meta")
    canvas.itemconfig(texto_meta_btn, tags="btn_meta")

    canvas.tag_bind(
        "btn_meta",
        "<Button-1>",
        lambda e: guardar_meta_actual()
    )

    canvas.tag_bind(
        "btn_meta",
        "<Enter>",
        lambda e: canvas.config(cursor="hand2")
    )

    canvas.tag_bind(
        "btn_meta",
        "<Leave>",
        lambda e: canvas.config(cursor="")
    )

    # -------- TRANSFERIR A AHORROS --------

    canvas.create_text(
        250, 635,
        text="TRANSFERIR DINERO A MIS AHORROS",
        fill=dorado,
        font=("Arial", 11, "bold")
    )

    entrada_dinero = Entry(
        ventana,
        font=("Arial", 12),
        bg=gris,
        fg=blanco,
        insertbackground=blanco,
        bd=0,
        justify="center"
    )

    canvas.create_window(
        250, 660,
        window=entrada_dinero,
        width=340,
        height=30
    )

    # -------- FUNCION TRANSFERIR --------

    def transferir():

        try:

            dinero = int(entrada_dinero.get())

            if dinero <= 0:
                raise ValueError

            saldos = obtener_saldos(usuario_id)

            if saldos is None:

                canvas.itemconfig(
                    mensaje,
                    text="No se encontró la cuenta",
                    fill="#FF5555"
                )

                return

            if dinero > saldos["saldo"]:

                canvas.itemconfig(
                    mensaje,
                    text="Saldo principal insuficiente",
                    fill="#FF5555"
                )

                return

            # Descontar saldo principal

            resultado_saldo = actualizar_saldo(
                usuario_id,
                -dinero
            )

            if not resultado_saldo:
                return

            # Agregar a los ahorros

            resultado_ahorro = actualizar_ahorros(
                usuario_id,
                dinero
            )

            if not resultado_ahorro:

                actualizar_saldo(
                    usuario_id,
                    dinero
                )

                canvas.itemconfig(
                    mensaje,
                    text="No se pudo completar la transferencia",
                    fill="#FF5555"
                )

                return

            # Registrar movimiento

            registrar_movimiento(
                usuario_id,
                "TRANSFERENCIA A AHORROS",
                "Dinero enviado desde saldo principal",
                dinero
            )

            entrada_dinero.delete(0, END)

            canvas.itemconfig(
                mensaje,
                text="Dinero transferido correctamente",
                fill=dorado
            )

            actualizar()

        except ValueError:

            canvas.itemconfig(
                mensaje,
                text="Ingresa una cantidad entera válida",
                fill="#FF5555"
            )

    # -------- BOTON TRANSFERIR --------

    id_transferir = rectangulo_redondeado(
        150, 680, 350, 720,
        radio=12,
        fill=dorado
    )

    texto_transferir = canvas.create_text(
        250, 700,
        text="TRANSFERIR",
        fill="#000000",
        font=("Arial", 10, "bold")
    )

    canvas.itemconfig(
        id_transferir,
        tags="btn_transferir"
    )

    canvas.itemconfig(
        texto_transferir,
        tags="btn_transferir"
    )

    canvas.tag_bind(
        "btn_transferir",
        "<Button-1>",
        lambda e: transferir()
    )

    canvas.tag_bind(
        "btn_transferir",
        "<Enter>",
        lambda e: canvas.config(cursor="hand2")
    )

    canvas.tag_bind(
        "btn_transferir",
        "<Leave>",
        lambda e: canvas.config(cursor="")
    )

    # -------- BOTON VOLVER --------

    id_volver = rectangulo_redondeado(
        20, 20, 100, 50,
        radio=12,
        fill=gris
    )

    texto_volver = canvas.create_text(
        60, 35,
        text="← Volver",
        fill=blanco,
        font=("Arial", 10)
    )

    canvas.itemconfig(
        id_volver,
        tags="btn_volver"
    )

    canvas.itemconfig(
        texto_volver,
        tags="btn_volver"
    )

    def on_click_volver(e):

        from iniciarsesion import ventana_ingreso_aplicacion

        ventana.destroy()

        temp = Tk()
        temp.withdraw()

        ventana_ingreso_aplicacion(temp, cuenta)

    canvas.tag_bind(
        "btn_volver",
        "<Button-1>",
        on_click_volver
    )

    canvas.tag_bind(
        "btn_volver",
        "<Enter>",
        lambda e: canvas.config(cursor="hand2")
    )

    canvas.tag_bind(
        "btn_volver",
        "<Leave>",
        lambda e: canvas.config(cursor="")
    )

    actualizar()

    ventana.mainloop()
