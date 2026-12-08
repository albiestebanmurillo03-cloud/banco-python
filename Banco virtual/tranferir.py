from tkinter import *
import csv
import os
import random

from base_datos import realizar_transferencia, obtener_saldos


# =========================================================
#        BUSCAR NOMBRE DEL DESTINATARIO EN EL CSV
# =========================================================

def buscar_nombre_destinatario(celular):

    ruta_csv = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "usuarios.csv"
    )

    nombres_aleatorios = [
        "Santiago Morales",
        "Valentina Ríos",
        "Mateo Castillo",
        "Isabella Torres",
        "Samuel Herrera",
        "Camila Restrepo",
        "Daniel Cárdenas",
        "Mariana López",
        "Sebastián Vargas",
        "Luciana Ramírez"
    ]

    if os.path.exists(ruta_csv):

        with open(ruta_csv, "r", newline="", encoding="utf-8") as archivo:

            lector = csv.DictReader(archivo)

            for fila in lector:

                celular_csv = (
                    fila.get("celular", "")
                    or fila.get("telefono", "")
                    or fila.get("numero_telefonico", "")
                ).strip()

                if celular_csv == celular:

                    nombre = fila.get("nombre", "").strip()

                    if nombre:
                        return nombre

    # Si el número no está en el CSV, mostrar un nombre aleatorio
    return random.choice(nombres_aleatorios)


# =========================================================
#             VENTANA DE TRANSFERENCIA
# =========================================================

def ventana_tranferir(nueva, cuenta):

    nueva.destroy()

    ventana_nueva_tranferir = Tk()
    ventana_nueva_tranferir.geometry("500x650")
    ventana_nueva_tranferir.title("AURELIUS BANK")
    ventana_nueva_tranferir.resizable(False, False)
    ventana_nueva_tranferir.configure(bg="#151515")

    dorado = "#D4AF37"
    blanco = "#FFFFFF"
    gris = "#2B2D2F"

    canvas3 = Canvas(
        ventana_nueva_tranferir,
        width=500,
        height=650,
        bg="#151515",
        highlightthickness=0
    )
    canvas3.pack()

    # =============== RECTANGULO REDONDEADO =================

    def rectangulo_redondeado(x1, y1, x2, y2, radio=20, **kwargs):

        puntos = [
            x1+radio, y1, x2-radio, y1,
            x2, y1, x2, y1+radio,
            x2, y2-radio, x2, y2,
            x2-radio, y2, x1+radio, y2,
            x1, y2, x1, y2-radio,
            x1, y1+radio, x1, y1
        ]

        return canvas3.create_polygon(
            puntos,
            **kwargs,
            smooth=True
        )

    # =============== ENCABEZADO =================

    canvas3.create_text(
        250, 35,
        text="AURELIUS BANK",
        fill=dorado,
        font=("Arial", 14, "bold")
    )

    canvas3.create_text(
        250, 90,
        text="Nueva transferencia",
        fill=blanco,
        font=("Arial", 25, "bold")
    )

    # =============== TARJETA PRINCIPAL =================

    rectangulo_redondeado(
        35, 140, 465, 530,
        radio=20,
        fill="#202020"
    )

    canvas3.create_text(
        75, 175,
        text="DATOS DEL DESTINATARIO",
        fill=dorado,
        font=("Arial", 11, "bold"),
        anchor="w"
    )

    # =============== CELULAR =================

    canvas3.create_text(
        85, 220,
        text="Número de celular",
        fill=blanco,
        font=("Arial", 11),
        anchor="w"
    )

    numero_telefonico = Entry(
        ventana_nueva_tranferir,
        bg=gris,
        fg=blanco,
        insertbackground=blanco,
        font=("Arial", 12),
        bd=0
    )

    canvas3.create_window(
        250, 250,
        window=numero_telefonico,
        width=350,
        height=32
    )

    # =============== VALOR =================

    canvas3.create_text(
        85, 305,
        text="Valor a transferir (COP)",
        fill=dorado,
        font=("Arial", 11, "bold"),
        anchor="w"
    )

    valor = Entry(
        ventana_nueva_tranferir,
        bg=gris,
        fg=blanco,
        insertbackground=blanco,
        font=("Arial", 16, "bold"),
        bd=0
    )

    canvas3.create_window(
        250, 340,
        window=valor,
        width=350,
        height=40
    )

    # =============== MENSAJE =================

    canvas3.create_text(
        85, 400,
        text="Mensaje (opcional)",
        fill=blanco,
        font=("Arial", 11),
        anchor="w"
    )

    mensaje = Text(
        ventana_nueva_tranferir,
        bg=gris,
        fg=blanco,
        insertbackground=blanco,
        font=("Arial", 11),
        bd=0,
        wrap=WORD
    )

    canvas3.create_window(
        250, 460,
        window=mensaje,
        width=350,
        height=90
    )

    resultado = canvas3.create_text(
        250, 555,
        text="",
        fill=dorado,
        font=("Arial", 10)
    )

    # =============== BOTÓN CONTINUAR =================

    id_continuar = rectangulo_redondeado(
        150, 575, 350, 620,
        radio=18,
        fill=dorado
    )

    texto_continuar = canvas3.create_text(
        250, 597,
        text="CONTINUAR",
        fill="#000000",
        font=("Arial", 12, "bold")
    )

    canvas3.itemconfig(id_continuar, tags="btn_continuar")
    canvas3.itemconfig(texto_continuar, tags="btn_continuar")

    def on_enter_continuar(e):
        canvas3.itemconfig(id_continuar, fill="#E8C547")

    def on_leave_continuar(e):
        canvas3.itemconfig(id_continuar, fill=dorado)

    def on_click_continuar(e):

        canvas3.itemconfig(id_continuar, fill="#C9A227")

        celular = numero_telefonico.get().strip()
        dinero = valor.get().strip()
        texto_mensaje = mensaje.get("1.0", END).strip()

        if celular == "" or dinero == "":

            canvas3.itemconfig(
                resultado,
                text="Completa los campos obligatorios",
                fill="#FF6666"
            )

        elif not celular.isdigit():

            canvas3.itemconfig(
                resultado,
                text="El celular debe contener solo números",
                fill="#FF6666"
            )

        elif not dinero.isdigit() or int(dinero) <= 0:

            canvas3.itemconfig(
                resultado,
                text="Ingresa un valor válido",
                fill="#FF6666"
            )

        else:

            # Buscar el nombre en el CSV
            nombre_destinatario = buscar_nombre_destinatario(celular)

            # Pasar el nombre a la confirmación
            ventana_confirmacion(
                ventana_nueva_tranferir,
                celular,
                dinero,
                texto_mensaje,
                cuenta,
                nombre_destinatario
            )

        canvas3.after(
            150,
            lambda: canvas3.itemconfig(id_continuar, fill=dorado)
        )

    canvas3.tag_bind("btn_continuar", "<Enter>", on_enter_continuar)
    canvas3.tag_bind("btn_continuar", "<Leave>", on_leave_continuar)
    canvas3.tag_bind("btn_continuar", "<Button-1>", on_click_continuar)

    canvas3.tag_bind(
        "btn_continuar",
        "<Enter>",
        lambda e: canvas3.config(cursor="hand2")
    )

    canvas3.tag_bind(
        "btn_continuar",
        "<Leave>",
        lambda e: canvas3.config(cursor="")
    )

    # =============== BOTÓN VOLVER =================

    id_volver = rectangulo_redondeado(
        20, 20, 100, 50,
        radio=12,
        fill="#2B2D2F"
    )

    texto_volver = canvas3.create_text(
        60, 35,
        text="← Volver",
        fill=blanco,
        font=("Arial", 10)
    )

    canvas3.itemconfig(id_volver, tags="btn_volver")
    canvas3.itemconfig(texto_volver, tags="btn_volver")

    def on_enter_volver(e):
        canvas3.itemconfig(id_volver, fill="#3A3C3E")

    def on_leave_volver(e):
        canvas3.itemconfig(id_volver, fill="#2B2D2F")

    def on_click_volver(e):

        from iniciarsesion import ventana_ingreso_aplicacion

        ventana_nueva_tranferir.destroy()

        temp = Tk()
        temp.withdraw()

        ventana_ingreso_aplicacion(temp, cuenta)

    canvas3.tag_bind("btn_volver", "<Enter>", on_enter_volver)
    canvas3.tag_bind("btn_volver", "<Leave>", on_leave_volver)
    canvas3.tag_bind("btn_volver", "<Button-1>", on_click_volver)

    canvas3.tag_bind(
        "btn_volver",
        "<Enter>",
        lambda e: canvas3.config(cursor="hand2")
    )

    canvas3.tag_bind(
        "btn_volver",
        "<Leave>",
        lambda e: canvas3.config(cursor="")
    )

    ventana_nueva_tranferir.mainloop()


# =========================================================
#          VENTANA DE CONFIRMACIÓN
# =========================================================

def ventana_confirmacion(
    ventana_anterior,
    celular,
    dinero,
    mensaje,
    cuenta,
    nombre_destinatario
):

    ventana_anterior.destroy()

    conf = Tk()
    conf.geometry("500x650")
    conf.title("AURELIUS BANK")
    conf.resizable(False, False)
    conf.configure(bg="#151515")

    dorado = "#D4AF37"
    blanco = "#FFFFFF"

    canvas = Canvas(
        conf,
        width=500,
        height=650,
        bg="#151515",
        highlightthickness=0
    )
    canvas.pack()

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

    canvas.create_text(
        250, 40,
        text="AURELIUS BANK",
        fill=dorado,
        font=("Arial", 14, "bold")
    )

    canvas.create_text(
        250, 95,
        text="Confirmar transferencia",
        fill=blanco,
        font=("Arial", 22, "bold")
    )

    rectangulo_redondeado(
        40, 150, 460, 420,
        radio=20,
        fill="#202020"
    )

    canvas.create_text(
        250, 190,
        text="Destinatario",
        fill="#AAAAAA",
        font=("Arial", 11)
    )

    # Nombre encontrado en el CSV o aleatorio
    canvas.create_text(
        250, 225,
        text=nombre_destinatario,
        fill=blanco,
        font=("Arial", 18, "bold")
    )

    canvas.create_text(
        250, 270,
        text=f"Celular: {celular}",
        fill="#CCCCCC",
        font=("Arial", 13)
    )

    canvas.create_text(
        250, 320,
        text="Valor a transferir",
        fill="#AAAAAA",
        font=("Arial", 11)
    )

    canvas.create_text(
        250, 360,
        text=f"$ {int(dinero):,}".replace(",", "."),
        fill=dorado,
        font=("Arial", 28, "bold")
    )

    if mensaje:

        canvas.create_text(
            250, 400,
            text=f'"{mensaje}"',
            fill="#AAAAAA",
            font=("Arial", 11, "italic")
        )

    # ========== BOTÓN ACEPTAR ==========

    id_aceptar = rectangulo_redondeado(
        60, 480, 230, 535,
        radio=18,
        fill=dorado
    )

    texto_aceptar = canvas.create_text(
        145, 507,
        text="ACEPTAR",
        fill="#000000",
        font=("Arial", 13, "bold")
    )

    canvas.itemconfig(id_aceptar, tags="btn_aceptar")
    canvas.itemconfig(texto_aceptar, tags="btn_aceptar")

    def on_enter_aceptar(e):
        canvas.itemconfig(id_aceptar, fill="#E8C547")

    def on_leave_aceptar(e):
        canvas.itemconfig(id_aceptar, fill=dorado)

    def on_click_aceptar(e):

        canvas.itemconfig(id_aceptar, fill="#C9A227")

        # Realizar transferencia simulada en la base de datos
        exito, mensaje_resultado = realizar_transferencia(
            usuario_id=cuenta["id"],
            celular_destino=celular,
            valor=float(dinero),
            mensaje=mensaje
        )

        if exito:

            ventana_exito(
                conf,
                dinero,
                cuenta
            )

        else:

            print(mensaje_resultado)

            canvas.itemconfig(
                id_aceptar,
                fill=dorado
            )

    canvas.tag_bind("btn_aceptar", "<Enter>", on_enter_aceptar)
    canvas.tag_bind("btn_aceptar", "<Leave>", on_leave_aceptar)
    canvas.tag_bind("btn_aceptar", "<Button-1>", on_click_aceptar)

    canvas.tag_bind(
        "btn_aceptar",
        "<Enter>",
        lambda e: canvas.config(cursor="hand2")
    )

    canvas.tag_bind(
        "btn_aceptar",
        "<Leave>",
        lambda e: canvas.config(cursor="")
    )

    # ========== BOTÓN CANCELAR ==========

    id_cancelar = rectangulo_redondeado(
        270, 480, 440, 535,
        radio=18,
        fill="#2B2D2F"
    )

    texto_cancelar = canvas.create_text(
        355, 507,
        text="CANCELAR",
        fill=blanco,
        font=("Arial", 13, "bold")
    )

    canvas.itemconfig(id_cancelar, tags="btn_cancelar")
    canvas.itemconfig(texto_cancelar, tags="btn_cancelar")

    def on_enter_cancelar(e):
        canvas.itemconfig(id_cancelar, fill="#3A3C3E")

    def on_leave_cancelar(e):
        canvas.itemconfig(id_cancelar, fill="#2B2D2F")

    def on_click_cancelar(e):

        conf.destroy()

        temp = Tk()
        temp.withdraw()

        ventana_tranferir(
            temp,
            cuenta
        )

    canvas.tag_bind("btn_cancelar", "<Enter>", on_enter_cancelar)
    canvas.tag_bind("btn_cancelar", "<Leave>", on_leave_cancelar)
    canvas.tag_bind("btn_cancelar", "<Button-1>", on_click_cancelar)

    canvas.tag_bind(
        "btn_cancelar",
        "<Enter>",
        lambda e: canvas.config(cursor="hand2")
    )

    canvas.tag_bind(
        "btn_cancelar",
        "<Leave>",
        lambda e: canvas.config(cursor="")
    )

    conf.mainloop()


# =========================================================
#          VENTANA DE ÉXITO
# =========================================================

def ventana_exito(ventana_anterior, dinero, cuenta):

    ventana_anterior.destroy()

    exito = Tk()
    exito.geometry("500x650")
    exito.title("AURELIUS BANK")
    exito.resizable(False, False)
    exito.configure(bg="#151515")

    dorado = "#D4AF37"
    blanco = "#FFFFFF"

    canvas = Canvas(
        exito,
        width=500,
        height=650,
        bg="#151515",
        highlightthickness=0
    )
    canvas.pack()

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

    canvas.create_oval(
        175, 160, 325, 310,
        outline=dorado,
        width=6
    )

    canvas.create_text(
        250, 235,
        text="✓",
        fill=dorado,
        font=("Arial", 70, "bold")
    )

    canvas.create_text(
        250, 360,
        text="¡Transferencia exitosa!",
        fill=blanco,
        font=("Arial", 22, "bold")
    )

    canvas.create_text(
        250, 410,
        text=f"Se enviaron $ {int(dinero):,}".replace(",", "."),
        fill=dorado,
        font=("Arial", 16)
    )

    canvas.create_text(
        250, 450,
        text="",
        fill="#AAAAAA",
        font=("Arial", 13)
    )

    # ========== BOTÓN VOLVER AL INICIO ==========

    id_inicio = rectangulo_redondeado(
        150, 530, 350, 580,
        radio=18,
        fill=dorado
    )

    texto_inicio = canvas.create_text(
        250, 555,
        text="VOLVER AL INICIO",
        fill="#000000",
        font=("Arial", 12, "bold")
    )

    canvas.itemconfig(id_inicio, tags="btn_inicio")
    canvas.itemconfig(texto_inicio, tags="btn_inicio")

    def on_enter_inicio(e):
        canvas.itemconfig(id_inicio, fill="#E8C547")

    def on_leave_inicio(e):
        canvas.itemconfig(id_inicio, fill=dorado)

    def on_click_inicio(e):

        from iniciarsesion import ventana_ingreso_aplicacion

        # Actualizar saldo de la cuenta
        saldos = obtener_saldos(cuenta["id"])

        if saldos:
            cuenta["saldo"] = str(saldos["saldo"])

        exito.destroy()

        temp = Tk()
        temp.withdraw()

        ventana_ingreso_aplicacion(
            temp,
            cuenta
        )

    canvas.tag_bind("btn_inicio", "<Enter>", on_enter_inicio)
    canvas.tag_bind("btn_inicio", "<Leave>", on_leave_inicio)
    canvas.tag_bind("btn_inicio", "<Button-1>", on_click_inicio)

    canvas.tag_bind(
        "btn_inicio",
        "<Enter>",
        lambda e: canvas.config(cursor="hand2")
    )

    canvas.tag_bind(
        "btn_inicio",
        "<Leave>",
        lambda e: canvas.config(cursor="")
    )

    exito.mainloop()