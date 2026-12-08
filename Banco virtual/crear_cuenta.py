from tkinter import *
import random
import string
from base_datos import crear_cuenta   # ← Importamos la función del backend

def ventana_crear_cuenta(principal):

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

    # -------- ENCABEZADO --------
    canvas.create_text(250, 40, text="AURELIUS BANK", fill=dorado, font=("Arial", 19, "bold"))
    canvas.create_text(250, 90, text="Crear cuenta", fill=blanco, font=("Arial", 23, "bold"))
    canvas.create_text(250, 120, text="Bienvenido a una nueva experiencia", fill="#AAAAAA", font=("Arial", 10))

    # -------- TARJETA --------
    canvas.create_rectangle(35, 150, 465, 570, fill=gris, outline=dorado, width=2)

    # -------- FUNCION PARA CAMPOS --------
    def crear_campo(titulo, posicion, ocultar=False):
        canvas.create_text(80, posicion, text=titulo, fill=blanco, font=("Arial", 10, "bold"), anchor="w")

        entrada = Entry(
            ventana,
            font=("Arial", 12),
            bg="#202124",
            fg=blanco,
            insertbackground=blanco,
            relief="flat",
            show="*" if ocultar else ""
        )
        entrada.place(x=75, y=posicion + 15, width=350, height=30)
        return entrada

    # -------- DATOS DEL USUARIO --------
    nombre = crear_campo("NOMBRE COMPLETO", 175)
    documento = crear_campo("DOCUMENTO (FICTICIO)", 250)
    usuario = crear_campo("NOMBRE DE USUARIO", 325)
    contrasena = crear_campo("CONTRASEÑA", 400, True)
    confirmar = crear_campo("CONFIRMAR CONTRASEÑA", 475, True)

    # -------- MENSAJE --------
    mensaje = canvas.create_text(250, 545, text="", fill=blanco, font=("Arial", 9))

    # -------- CREAR CUENTA (CONECTADO AL BACKEND) --------
    def crear():
        nombre_usuario = nombre.get().strip()
        numero_documento = documento.get().strip()
        nombre_usuario_login = usuario.get().strip()
        clave = contrasena.get()
        confirmar_clave = confirmar.get()

        # Validaciones básicas
        if not nombre_usuario or not numero_documento or not nombre_usuario_login or not clave or not confirmar_clave:
            canvas.itemconfig(mensaje, text="Completa todos los campos", fill="#FF5555")
            return

        if clave != confirmar_clave:
            canvas.itemconfig(mensaje, text="Las contraseñas no coinciden", fill="#FF5555")
            return

        # ===== LLAMADA AL BACKEND =====
        exito, mensaje_resultado = crear_cuenta(
            nombre=nombre_usuario,
            documento=numero_documento,
            usuario=nombre_usuario_login,
            contrasena=clave
        )

        if exito:
            canvas.itemconfig(mensaje, text=mensaje_resultado + "\nYa puedes iniciar sesión", fill="#55CC88")
            
            # Limpiar los campos después de crear la cuenta
            nombre.delete(0, END)
            documento.delete(0, END)
            usuario.delete(0, END)
            contrasena.delete(0, END)
            confirmar.delete(0, END)
        else:
            canvas.itemconfig(mensaje, text=mensaje_resultado, fill="#FF5555")

    # -------- BOTON REGISTRAR --------
    boton_crear = Button(
        ventana,
        text="CREAR CUENTA",
        command=crear,
        bg=dorado,
        fg="#151515",
        font=("Arial", 11, "bold"),
        relief="flat",
        cursor="hand2"
    )
    boton_crear.place(x=125, y=585, width=250, height=38)

    # -------- VOLVER --------
    boton_volver = Button(
        ventana,
        text="Volver",
        command=ventana.destroy,
        bg=gris,
        fg=blanco,
        font=("Arial", 9),
        relief="flat",
        cursor="hand2"
    )
    boton_volver.place(x=15, y=20, width=65, height=28)