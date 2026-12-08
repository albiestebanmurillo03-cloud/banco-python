from tkinter import *
import random
from iniciarsesion import ventana_ingreso_aplicacion
from crear_cuenta import ventana_crear_cuenta
from contraseña import ventana_recuperar
from base_datos import iniciar_sesion  
oppen = Tk()
oppen.geometry("400x600")
oppen.title("AURELIUS BANK")
oppen.resizable(False, False)

#------- ENTRADA REDONDEADO -------------------
def rectangulo_redondeado(x1, y1, x2, y2, radio=20, **kwargs):
    puntos = [
        x1+radio, y1, x2-radio, y1, x2, y1, x2, y1+radio,
        x2, y2-radio, x2, y2, x2-radio, y2, x1+radio, y2,
        x1, y2, x1, y2-radio, x1, y1+radio, x1, y1
    ]
    return canvas.create_polygon(puntos, **kwargs, smooth=True)


# ---------------- COLOR FONDO --------------------
colores = [
    "#101010", "#151515", "#1B1B1B", "#202020",
    "#252525", "#292929", "#303030"
]

canvas = Canvas(oppen, width=400, height=600, bg="#303030", highlightthickness=0)
canvas.pack()

# Color Fondo (triángulos)
columnas = 5
filas = 8
puntos = []

for fila in range(filas + 1):
    linea = []
    for columna in range(columnas + 1):
        x = columna * 80 + random.randint(-15, 15)
        y = fila * 75 + random.randint(-15, 15)
        x = max(0, min(x, 400))
        y = max(0, min(y, 600))
        linea.append((x, y))
    puntos.append(linea)

for fila in range(filas):
    for columna in range(columnas):
        p1 = puntos[fila][columna]
        p2 = puntos[fila][columna + 1]
        p3 = puntos[fila + 1][columna]
        p4 = puntos[fila + 1][columna + 1]

        x = columna * 80
        y = fila * 75

        zona = (
            x < 130 or
            y > 430 or
            (x > 240 and y > 320) or
            (x < 160 and y < 200)
        )

        if zona:
            for triangulo in [[p1, p2, p3], [p2, p3, p4]]:
                coordenadas = []
                for punto in triangulo:
                    coordenadas.extend(punto)
                canvas.create_polygon(coordenadas, fill=random.choice(colores), outline="#202020", width=1)


# --- LOGO Y NOMBRE DEL BANCO ---
canvas.create_polygon(
    135, 210, 115, 155, 165, 175, 200, 135,
    235, 175, 285, 155, 265, 210,
    fill="#D4AF37", outline="#F5D76E", width=3
)

canvas.create_rectangle(145, 210, 255, 225, fill="#D4AF37", outline="#F5D76E")
canvas.create_text(200, 250, text="AURELIUS", fill="#D4AF37", font=("Times New Roman", 25, "bold"))
canvas.create_text(200, 285, text="BANK", fill="#FFFFFF", font=("Arial", 12))


# ---- CAMPOS DE ENTRADA ---------

# Usuario (antes decía Tarjeta de Identidad)
canvas.create_text(150, 320, text="Usuario", fill="#FFFFFF", font=('Arial', 12))
rectangulo_redondeado(80, 345, 320, 380, radio=20, fill="#2B2D2F")

usuario_entry = Entry(oppen, bg="#2B2D2F", fg="#FFFFFF", cursor="xterm",
                      insertbackground="#FFFFFF", font=("Arial", 12), bd=0)
canvas.create_window(200, 362, window=usuario_entry, width=220, height=22)


# Contraseña
canvas.create_text(123, 405, text="Contraseña", fill="#FFFFFF", font=('Arial', 12))
rectangulo_redondeado(80, 430, 320, 465, radio=20, fill="#2B2D2F")

contraseña = Entry(oppen, bg="#2B2D2F", fg="#FFFFFF", cursor="xterm",
                   insertbackground="#FFFFFF", font=("Arial", 12), bd=0, show="*")
canvas.create_window(200, 447, window=contraseña, width=220, height=22)


# Mensaje de error / éxito
mensaje = canvas.create_text(200, 475, text="", fill="#FF5555", font=("Arial", 9))


# ==================== BOTÓN INICIAR SESIÓN ====================
id_iniciar = rectangulo_redondeado(70, 490, 190, 525, radio=18, fill="#FFFFFF")
text_iniciar = canvas.create_text(130, 507, text="Iniciar Sesión", fill="#000000", font=("Arial", 11))

canvas.itemconfig(id_iniciar, tags='btn_iniciar')
canvas.itemconfig(text_iniciar, tags='btn_iniciar')

def on_enter_iniciar(e):
    canvas.itemconfig(id_iniciar, fill="#E0E0E0")

def on_leave_iniciar(e):
    canvas.itemconfig(id_iniciar, fill="#FFFFFF")

def on_click_iniciar(e):
    canvas.itemconfig(id_iniciar, fill="#CCCCCC")

    usuario = usuario_entry.get().strip()
    clave = contraseña.get()

    if not usuario or not clave:
        canvas.itemconfig(mensaje, text="Completa todos los campos", fill="#FF5555")
        canvas.after(150, lambda: canvas.itemconfig(id_iniciar, fill="#FFFFFF"))
        return

    # ===== AQUÍ SE CONECTA CON EL BACKEND =====
    cuenta = iniciar_sesion(usuario, clave)

    if cuenta is None:
        canvas.itemconfig(mensaje, text="Usuario o contraseña incorrectos", fill="#FF5555")
    else:
        canvas.itemconfig(mensaje, text="¡Bienvenido!", fill="#55CC88")
        # Pasamos la cuenta completa a la ventana principal
        ventana_ingreso_aplicacion(oppen, cuenta)

    canvas.after(150, lambda: canvas.itemconfig(id_iniciar, fill="#FFFFFF"))

canvas.tag_bind('btn_iniciar', "<Enter>", on_enter_iniciar)
canvas.tag_bind('btn_iniciar', "<Leave>", on_leave_iniciar)
canvas.tag_bind('btn_iniciar', "<Button-1>", on_click_iniciar)
canvas.tag_bind('btn_iniciar', "<Enter>", lambda e: canvas.config(cursor="hand2"))
canvas.tag_bind('btn_iniciar', "<Leave>", lambda e: canvas.config(cursor=""))


# Texto "O"
canvas.create_text(200, 507, text="O", fill="#FFFFFF", font=('Arial', 12))


# ==================== BOTÓN CREAR CUENTA ====================
id_crear = rectangulo_redondeado(210, 490, 330, 525, radio=18, fill="#FFFFFF")
text_crear = canvas.create_text(270, 507, text="Crear Cuenta", fill="#000000", font=("Arial", 11))

canvas.itemconfig(id_crear, tags='btn_crear')
canvas.itemconfig(text_crear, tags='btn_crear')

def on_enter_crear(e):
    canvas.itemconfig(id_crear, fill="#E0E0E0")

def on_leave_crear(e):
    canvas.itemconfig(id_crear, fill="#FFFFFF")

def on_click_crear(e):
    canvas.itemconfig(id_crear, fill="#CCCCCC")
    ventana_crear_cuenta(oppen)
    canvas.after(150, lambda: canvas.itemconfig(id_crear, fill="#FFFFFF"))

canvas.tag_bind('btn_crear', "<Enter>", on_enter_crear)
canvas.tag_bind('btn_crear', "<Leave>", on_leave_crear)
canvas.tag_bind('btn_crear', "<Button-1>", on_click_crear)
canvas.tag_bind('btn_crear', "<Enter>", lambda e: canvas.config(cursor="hand2"))
canvas.tag_bind('btn_crear', "<Leave>", lambda e: canvas.config(cursor=""))


# ==================== BOTÓN CONTRASEÑA OLVIDADA ====================
id_olvidada = rectangulo_redondeado(140, 545, 260, 570, radio=15, fill="#FFFFFF")
text_olvidada = canvas.create_text(200, 557, text="Contraseña Olvidada", fill="#000000", font=("Arial", 8))

canvas.itemconfig(id_olvidada, tags='btn_olvidada')
canvas.itemconfig(text_olvidada, tags='btn_olvidada')

def on_enter_olvidada(e):
    canvas.itemconfig(id_olvidada, fill="#E0E0E0")

def on_leave_olvidada(e):
    canvas.itemconfig(id_olvidada, fill="#FFFFFF")

def on_click_olvidada(e):
    canvas.itemconfig(id_olvidada, fill="#CCCCCC")
    ventana_recuperar(oppen)
    canvas.after(150, lambda: canvas.itemconfig(id_olvidada, fill="#FFFFFF"))

canvas.tag_bind('btn_olvidada', "<Enter>", on_enter_olvidada)
canvas.tag_bind('btn_olvidada', "<Leave>", on_leave_olvidada)
canvas.tag_bind('btn_olvidada', "<Button-1>", on_click_olvidada)
canvas.tag_bind('btn_olvidada', "<Enter>", lambda e: canvas.config(cursor="hand2"))
canvas.tag_bind('btn_olvidada', "<Leave>", lambda e: canvas.config(cursor=""))


oppen.mainloop()