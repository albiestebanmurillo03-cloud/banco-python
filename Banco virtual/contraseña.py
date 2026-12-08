from tkinter import *
import random
from base_datos import cambiar_contrasena, buscar_usuario   # ← Importamos del backend

def ventana_recuperar(principal):

    ventana = Toplevel(principal)
    ventana.geometry("500x650")
    ventana.title("AURELIUS BANK")
    ventana.resizable(False, False)
    ventana.configure(bg="#151515")

    dorado = "#D4AF37"
    blanco = "#FFFFFF"
    gris = "#2B2D2F"

    canvas = Canvas(ventana, width=500, height=650, bg="#151515", highlightthickness=0)
    canvas.pack()

    def rectangulo_redondeado(x1, y1, x2, y2, radio=18, **kwargs):
        puntos = [
            x1+radio, y1, x2-radio, y1,
            x2, y1, x2, y1+radio,
            x2, y2-radio, x2, y2,
            x2-radio, y2, x1+radio, y2,
            x1, y2, x1, y2-radio,
            x1, y1+radio, x1, y1
        ]
        return canvas.create_polygon(puntos, **kwargs, smooth=True)

    # -------- ENCABEZADO --------
    canvas.create_text(250, 40, text="AURELIUS BANK", fill=dorado, font=("Arial", 16, "bold"))
    canvas.create_text(250, 95, text="Recuperar contraseña", fill=blanco, font=("Arial", 22, "bold"))
    canvas.create_text(250, 130, text="Verifica tu cuenta para continuar", fill="#AAAAAA", font=("Arial", 10))

    # -------- TARJETA --------
    rectangulo_redondeado(35, 160, 465, 520, radio=20, fill=gris, outline=dorado, width=2)

    # -------- CAMPOS --------
    def crear_campo(titulo, y, ocultar=False):
        canvas.create_text(80, y, text=titulo, fill=blanco, font=("Arial", 10, "bold"), anchor="w")
        entrada = Entry(
            ventana,
            font=("Arial", 12),
            bg="#202124",
            fg=blanco,
            insertbackground=blanco,
            relief="flat",
            show="*" if ocultar else ""
        )
        entrada.place(x=75, y=y + 18, width=350, height=32)
        return entrada

    usuario = crear_campo("NOMBRE DE USUARIO", 185)
    codigo = crear_campo("CÓDIGO DE VERIFICACIÓN", 255)
    nueva = crear_campo("NUEVA CONTRASEÑA", 325, True)
    confirmar = crear_campo("CONFIRMAR CONTRASEÑA", 395, True)

    # -------- MENSAJE --------
    mensaje = canvas.create_text(250, 490, text="", fill=blanco, font=("Arial", 10))

    codigo_generado = ""

    # -------- GENERAR CÓDIGO --------
    def generar_codigo():
        nonlocal codigo_generado

        nombre_usuario = usuario.get().strip()

        if nombre_usuario == "":
            canvas.itemconfig(mensaje, text="Escribe tu nombre de usuario", fill="#FF5555")
            return

        # Verificar si el usuario existe
        cuenta = buscar_usuario(nombre_usuario)
        if cuenta is None:
            canvas.itemconfig(mensaje, text="Ese usuario no existe", fill="#FF5555")
            return

        codigo_generado = str(random.randint(100000, 999999))
        canvas.itemconfig(mensaje, text=f"Código de prueba: {codigo_generado}", fill=dorado)

    # -------- VERIFICAR Y CAMBIAR CONTRASEÑA --------
    def verificar():
        nombre_usuario = usuario.get().strip()

        if codigo_generado == "":
            canvas.itemconfig(mensaje, text="Primero genera un código", fill="#FF5555")
            return

        if codigo.get().strip() != codigo_generado:
            canvas.itemconfig(mensaje, text="Código incorrecto", fill="#FF5555")
            return

        if nueva.get() == "" or confirmar.get() == "":
            canvas.itemconfig(mensaje, text="Completa las contraseñas", fill="#FF5555")
            return

        if nueva.get() != confirmar.get():
            canvas.itemconfig(mensaje, text="Las contraseñas no coinciden", fill="#FF5555")
            return

        # ===== AQUÍ SE CONECTA CON EL BACKEND =====
        exito = cambiar_contrasena(nombre_usuario, nueva.get())

        if exito:
            canvas.itemconfig(mensaje, text="¡Contraseña actualizada correctamente!", fill="#55CC88")
            # Cerrar la ventana después de 1.5 segundos
            ventana.after(1500, ventana.destroy)
        else:
            canvas.itemconfig(mensaje, text="Error al cambiar la contraseña", fill="#FF5555")

    # -------- BOTÓN GENERAR CÓDIGO --------
    id_generar = rectangulo_redondeado(100, 545, 400, 585, radio=15, fill=dorado)
    texto_generar = canvas.create_text(250, 565, text="GENERAR CÓDIGO", fill="#000000", font=("Arial", 11, "bold"))

    canvas.itemconfig(id_generar, tags="btn_generar")
    canvas.itemconfig(texto_generar, tags="btn_generar")

    def on_enter_generar(e):
        canvas.itemconfig(id_generar, fill="#E8C547")

    def on_leave_generar(e):
        canvas.itemconfig(id_generar, fill=dorado)

    def on_click_generar(e):
        canvas.itemconfig(id_generar, fill="#C9A227")
        generar_codigo()
        canvas.after(150, lambda: canvas.itemconfig(id_generar, fill=dorado))

    canvas.tag_bind("btn_generar", "<Enter>", on_enter_generar)
    canvas.tag_bind("btn_generar", "<Leave>", on_leave_generar)
    canvas.tag_bind("btn_generar", "<Button-1>", on_click_generar)
    canvas.tag_bind("btn_generar", "<Enter>", lambda e: canvas.config(cursor="hand2"))
    canvas.tag_bind("btn_generar", "<Leave>", lambda e: canvas.config(cursor=""))

    # -------- BOTÓN VERIFICAR --------
    id_verificar = rectangulo_redondeado(100, 595, 400, 635, radio=15, fill=gris)
    texto_verificar = canvas.create_text(250, 615, text="VERIFICAR Y CAMBIAR", fill=blanco, font=("Arial", 11, "bold"))

    canvas.itemconfig(id_verificar, tags="btn_verificar")
    canvas.itemconfig(texto_verificar, tags="btn_verificar")

    def on_enter_verificar(e):
        canvas.itemconfig(id_verificar, fill="#3A3C3E")

    def on_leave_verificar(e):
        canvas.itemconfig(id_verificar, fill=gris)

    def on_click_verificar(e):
        canvas.itemconfig(id_verificar, fill="#1F2123")
        verificar()
        canvas.after(150, lambda: canvas.itemconfig(id_verificar, fill=gris))

    canvas.tag_bind("btn_verificar", "<Enter>", on_enter_verificar)
    canvas.tag_bind("btn_verificar", "<Leave>", on_leave_verificar)
    canvas.tag_bind("btn_verificar", "<Button-1>", on_click_verificar)
    canvas.tag_bind("btn_verificar", "<Enter>", lambda e: canvas.config(cursor="hand2"))
    canvas.tag_bind("btn_verificar", "<Leave>", lambda e: canvas.config(cursor=""))

    # -------- BOTÓN VOLVER --------
    id_volver = rectangulo_redondeado(20, 20, 100, 50, radio=12, fill=gris)
    texto_volver = canvas.create_text(60, 35, text="← Volver", fill=blanco, font=("Arial", 10))

    canvas.itemconfig(id_volver, tags="btn_volver")
    canvas.itemconfig(texto_volver, tags="btn_volver")

    def on_enter_volver(e):
        canvas.itemconfig(id_volver, fill="#3A3C3E")

    def on_leave_volver(e):
        canvas.itemconfig(id_volver, fill=gris)

    def on_click_volver(e):
        ventana.destroy()

    canvas.tag_bind("btn_volver", "<Enter>", on_enter_volver)
    canvas.tag_bind("btn_volver", "<Leave>", on_leave_volver)
    canvas.tag_bind("btn_volver", "<Button-1>", on_click_volver)
    canvas.tag_bind("btn_volver", "<Enter>", lambda e: canvas.config(cursor="hand2"))
    canvas.tag_bind("btn_volver", "<Leave>", lambda e: canvas.config(cursor=""))