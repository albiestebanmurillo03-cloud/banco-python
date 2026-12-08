from tkinter import *
import random
from tranferir import ventana_tranferir
from tarjeta import ventana_crear_tarjeta
from ahorro import ventana_nueva_ahorros
from movimientos import ventana_movimientos
from base_datos import obtener_saldos  


def ventana_ingreso_aplicacion(principal, cuenta):
    """
    cuenta → es el diccionario que devuelve iniciar_sesion()
    """

    principal.destroy()
    nueva = Tk()
    nueva.geometry("500x650")
    nueva.title("AURELIUS BANK")
    nueva.resizable(False, False)
    nueva.configure(bg="#000000")

    canvas2 = Canvas(nueva, width=500, height=650, bg="#000000", highlightthickness=0)
    canvas2.pack()

    # Fondo de triángulos
    colores_oscuro = [
        "#0a0a0a", "#0f0f0f", "#141414", "#191919",
        "#1e1e1e", "#232323", "#282828", "#2d2d2d", "#333333"
    ]

    cols = 20
    rows = 4
    puntos2 = []

    for fila in range(rows + 1):
        linea = []
        for columna in range(cols + 1):
            x = columna * (500 / cols) + random.randint(-20, 20)
            y = fila * 55 + random.randint(-15, 15)
            x = max(0, min(x, 500))
            y = max(0, min(y, 230))
            linea.append((x, y))
        puntos2.append(linea)

    for fila in range(rows):
        for columna in range(cols):
            p1 = puntos2[fila][columna]
            p2 = puntos2[fila][columna + 1]
            p3 = puntos2[fila + 1][columna]
            p4 = puntos2[fila + 1][columna + 1]

            for tri in [[p1, p2, p3], [p2, p3, p4]]:
                coords = []
                for p in tri:
                    coords.extend(p)
                canvas2.create_polygon(
                    coords,
                    fill=random.choice(colores_oscuro),
                    outline="#0d0d0d",
                    width=1
                )

    def rectangulo_redondeado(x1, y1, x2, y2, radio=20, **kwargs):
        puntos = [
            x1+radio, y1, x2-radio, y1, x2, y1, x2, y1+radio,
            x2, y2-radio, x2, y2, x2-radio, y2, x1+radio, y2,
            x1, y2, x1, y2-radio, x1, y1+radio, x1, y1
        ]
        return canvas2.create_polygon(puntos, **kwargs, smooth=True)

    # Llamamos a la decoración pasando también la cuenta
    decoracion(canvas2, rectangulo_redondeado, nueva, cuenta)
    nueva.mainloop()


def decoracion(canvas2, rectangulo_redondeado, nueva, cuenta):

    dorado = "#D4AF37"
    blanco = "#FFFFFF"

    # Obtener saldo real del usuario
    saldos = obtener_saldos(cuenta["id"])
    saldo_actual = saldos["saldo"] if saldos else 0

    # Formatear el saldo con puntos de miles
    saldo_formateado = f"$ {saldo_actual:,.0f}".replace(",", ".")

    # =============== SALDO SUPERIOR ===============
    canvas2.create_text(250, 30, text="AURELIUS BANK", fill=dorado, font=("Arial", 14, "bold"))

    # Nombre real del usuario
    nombre_usuario = cuenta.get("nombre", "Usuario")
    canvas2.create_text(250, 75, text=f"Hola, {nombre_usuario.split()[0]}", fill=blanco, font=("Arial", 28, "bold"))

    canvas2.create_text(250, 120, text="SALDO DISPONIBLE", fill="#AAAAAA", font=("Arial", 11))

    # Saldo real
    canvas2.create_text(250, 160, text=saldo_formateado, fill=blanco, font=("Arial", 34, "bold"))

    canvas2.create_text(250, 195, text="COP  |  CUENTA PRINCIPAL", fill="#888888", font=("Arial", 9))

    # ==================== 1. TRANSFERIR ====================
    id_transferir = rectangulo_redondeado(20, 290, 240, 440, radio=18, fill="#2B2D2F")

    flecha1 = canvas2.create_line(112, 335, 145, 335, fill=dorado, width=2, arrow=LAST)
    flecha2 = canvas2.create_line(145, 347, 112, 347, fill=dorado, width=2, arrow=LAST)
    text_transferir = canvas2.create_text(130, 400, text="Transferir", fill=blanco, font=("Arial", 14, "bold"))

    canvas2.itemconfig(id_transferir, tags='btn_transferir')
    canvas2.itemconfig(flecha1, tags='btn_transferir')
    canvas2.itemconfig(flecha2, tags='btn_transferir')
    canvas2.itemconfig(text_transferir, tags='btn_transferir')

    def on_enter_transferir(e):
        canvas2.itemconfig(id_transferir, fill="#3A3C3E")

    def on_leave_transferir(e):
        canvas2.itemconfig(id_transferir, fill="#2B2D2F")

    def on_click_transferir(e):
        canvas2.itemconfig(id_transferir, fill="#1F2123")
        # Pasamos también la cuenta a la ventana de transferencia
        ventana_tranferir(nueva, cuenta)
        canvas2.after(150, lambda: canvas2.itemconfig(id_transferir, fill="#2B2D2F"))

    canvas2.tag_bind('btn_transferir', "<Enter>", on_enter_transferir)
    canvas2.tag_bind('btn_transferir', "<Leave>", on_leave_transferir)
    canvas2.tag_bind('btn_transferir', "<Button-1>", on_click_transferir)
    canvas2.tag_bind('btn_transferir', "<Enter>", lambda e: canvas2.config(cursor="hand2"))
    canvas2.tag_bind('btn_transferir', "<Leave>", lambda e: canvas2.config(cursor=""))

    # ==================== 2. MOVIMIENTOS ====================
    id_movimientos = rectangulo_redondeado(260, 290, 480, 440, radio=18, fill="#2B2D2F")

    icono_peso = canvas2.create_text(370, 345, text="$", fill=dorado, font=("Arial", 25, "bold"))
    text_movimientos = canvas2.create_text(370, 400, text="Movimientos", fill=blanco, font=("Arial", 13, "bold"))

    canvas2.itemconfig(id_movimientos, tags='btn_movimientos')
    canvas2.itemconfig(icono_peso, tags='btn_movimientos')
    canvas2.itemconfig(text_movimientos, tags='btn_movimientos')

    def on_enter_movimientos(e):
        canvas2.itemconfig(id_movimientos, fill="#3A3C3E")

    def on_leave_movimientos(e):
        canvas2.itemconfig(id_movimientos, fill="#2B2D2F")

    def on_click_movimientos(e):
        canvas2.itemconfig(id_movimientos, fill="#1F2123")
        ventana_movimientos(nueva, cuenta)
        canvas2.after(150, lambda: canvas2.itemconfig(id_movimientos, fill="#2B2D2F"))

    canvas2.tag_bind('btn_movimientos', "<Enter>", on_enter_movimientos)
    canvas2.tag_bind('btn_movimientos', "<Leave>", on_leave_movimientos)
    canvas2.tag_bind('btn_movimientos', "<Button-1>", on_click_movimientos)
    canvas2.tag_bind('btn_movimientos', "<Enter>", lambda e: canvas2.config(cursor="hand2"))
    canvas2.tag_bind('btn_movimientos', "<Leave>", lambda e: canvas2.config(cursor=""))

    # ==================== 3. AHORROS ====================
    id_ahorros = rectangulo_redondeado(20, 460, 240, 610, radio=18, fill="#2B2D2F")

    icono_moneda = canvas2.create_oval(105, 495, 155, 545, outline=dorado, width=2)
    icono_simbolo = canvas2.create_text(130, 520, text="$", fill=dorado, font=("Arial", 25, "bold"))
    text_ahorro = canvas2.create_text(130, 575, text="Ahorros", fill=blanco, font=("Arial", 14, "bold"))

    canvas2.itemconfig(id_ahorros, tags='btn_ahorros')
    canvas2.itemconfig(icono_moneda, tags='btn_ahorros')
    canvas2.itemconfig(icono_simbolo, tags='btn_ahorros')
    canvas2.itemconfig(text_ahorro, tags='btn_ahorros')

    def on_enter_ahorros(e):
        canvas2.itemconfig(id_ahorros, fill="#3A3C3E")

    def on_leave_ahorros(e):
        canvas2.itemconfig(id_ahorros, fill="#2B2D2F")

    def on_click_ahorros(e):
        canvas2.itemconfig(id_ahorros, fill="#1F2123")
        ventana_nueva_ahorros(nueva, cuenta)
        canvas2.after(150, lambda: canvas2.itemconfig(id_ahorros, fill="#2B2D2F"))

    canvas2.tag_bind('btn_ahorros', "<Enter>", on_enter_ahorros)
    canvas2.tag_bind('btn_ahorros', "<Leave>", on_leave_ahorros)
    canvas2.tag_bind('btn_ahorros', "<Button-1>", on_click_ahorros)
    canvas2.tag_bind('btn_ahorros', "<Enter>", lambda e: canvas2.config(cursor="hand2"))
    canvas2.tag_bind('btn_ahorros', "<Leave>", lambda e: canvas2.config(cursor=""))

    # ==================== 4. TARJETA ====================
    id_tarjeta = rectangulo_redondeado(260, 460, 480, 610, radio=18, fill="#2B2D2F")

    rectangulo = canvas2.create_rectangle(345, 510, 395, 540, outline=dorado, width=2)
    linea = canvas2.create_line(346, 518, 394, 518, fill=dorado, width=4)
    rectangulo_2 = canvas2.create_rectangle(352, 525, 362, 533, outline=dorado, width=1)
    text_tarjeta = canvas2.create_text(370, 575, text="Tarjetas", fill=blanco, font=("Arial", 14, "bold"))

    canvas2.itemconfig(id_tarjeta, tags='btn_tarjeta')
    canvas2.itemconfig(rectangulo, tags='btn_tarjeta')
    canvas2.itemconfig(linea, tags='btn_tarjeta')
    canvas2.itemconfig(rectangulo_2, tags='btn_tarjeta')
    canvas2.itemconfig(text_tarjeta, tags='btn_tarjeta')

    def on_enter_tarjeta(e):
        canvas2.itemconfig(id_tarjeta, fill="#3A3C3E")

    def on_leave_tarjeta(e):
        canvas2.itemconfig(id_tarjeta, fill="#2B2D2F")

    def on_click_tarjeta(e):
        canvas2.itemconfig(id_tarjeta, fill="#1F2123")
        ventana_crear_tarjeta(nueva, cuenta)
        canvas2.after(150, lambda: canvas2.itemconfig(id_tarjeta, fill="#2B2D2F"))

    canvas2.tag_bind('btn_tarjeta', "<Enter>", on_enter_tarjeta)
    canvas2.tag_bind('btn_tarjeta', "<Leave>", on_leave_tarjeta)
    canvas2.tag_bind('btn_tarjeta', "<Button-1>", on_click_tarjeta)
    canvas2.tag_bind('btn_tarjeta', "<Enter>", lambda e: canvas2.config(cursor="hand2"))
    canvas2.tag_bind('btn_tarjeta', "<Leave>", lambda e: canvas2.config(cursor=""))