from tkinter import *
from base_datos import obtener_tarjeta

def ventana_crear_tarjeta(nueva, cuenta):

    nueva.destroy()

    ventana = Tk()
    ventana.geometry("500x650")
    ventana.title("AURELIUS BANK")
    ventana.resizable(False, False)
    ventana.configure(bg="#151515")

    dorado = "#D4AF37"
    blanco = "#FFFFFF"
    gris = "#2B2D2F"

    canvas = Canvas(ventana, width=500, height=650, bg="#151515", highlightthickness=0)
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
        return canvas.create_polygon(puntos, **kwargs, smooth=True)

    # =============== ENCABEZADO =================
    canvas.create_text(250, 40, text="AURELIUS BANK", fill=dorado, font=("Arial", 14, "bold"))
    canvas.create_text(250, 95, text="Mi tarjeta", fill=blanco, font=("Arial", 27, "bold"))
    canvas.create_text(250, 130, text="Tu tarjeta virtual", fill="#AAAAAA", font=("Arial", 11))

    # =============== OBTENER DATOS REALES =================
    nombre_titular = cuenta.get("nombre", "USUARIO AURELIUS").upper()
    numero_tarjeta = obtener_tarjeta(cuenta["id"]) or "AUR-000000"

    # Formateamos el número de tarjeta para que se vea más bonito
    # Ejemplo: AUR-A1B2C3 → AUR A1B2 C3
    if len(numero_tarjeta) > 7:
        numero_mostrar = f"{numero_tarjeta[:3]} {numero_tarjeta[4:8]} {numero_tarjeta[8:]}"
    else:
        numero_mostrar = numero_tarjeta

    vencimiento = "12/30"

    # =============== DISEÑO DE LA TARJETA =================
    rectangulo_redondeado(40, 180, 460, 420, radio=22, fill="#1A1A1A", outline=dorado, width=2)

    # Nombre del banco
    canvas.create_text(75, 215, text="AURELIUS BANK", fill=dorado, font=("Arial", 16, "bold"), anchor="w")

    # Chip
    canvas.create_rectangle(75, 255, 130, 295, fill=dorado, outline="")
    canvas.create_rectangle(80, 260, 125, 290, fill="#C9A227", outline="")

    # Letra decorativa
    canvas.create_text(420, 275, text="A", fill=dorado, font=("Arial", 36, "bold"))

    # Número de tarjeta real
    canvas.create_text(250, 340, text=numero_mostrar, fill=blanco, font=("Arial", 20, "bold"))

    # Titular real
    canvas.create_text(75, 385, text=nombre_titular, fill=blanco, font=("Arial", 11, "bold"), anchor="w")

    # Vencimiento
    canvas.create_text(425, 385, text="EXP " + vencimiento, fill=dorado, font=("Arial", 11), anchor="e")

    # =============== ESTADO =================
    canvas.create_text(250, 470, text="ESTADO DE LA TARJETA", fill=dorado, font=("Arial", 12, "bold"))
    canvas.create_text(250, 510, text="●  ACTIVA", fill="#55CC88", font=("Arial", 14, "bold"))

    # =============== BOTÓN VOLVER =================
    id_volver = rectangulo_redondeado(160, 560, 340, 610, radio=18, fill=gris)
    texto_volver = canvas.create_text(250, 585, text="VOLVER", fill=blanco, font=("Arial", 12, "bold"))

    canvas.itemconfig(id_volver, tags="btn_volver")
    canvas.itemconfig(texto_volver, tags="btn_volver")

    def on_enter_volver(e):
        canvas.itemconfig(id_volver, fill="#3A3C3E")

    def on_leave_volver(e):
        canvas.itemconfig(id_volver, fill=gris)

    def on_click_volver(e):
        from iniciarsesion import ventana_ingreso_aplicacion
        ventana.destroy()
        temp = Tk()
        temp.withdraw()
        ventana_ingreso_aplicacion(temp, cuenta)

    canvas.tag_bind("btn_volver", "<Enter>", on_enter_volver)
    canvas.tag_bind("btn_volver", "<Leave>", on_leave_volver)
    canvas.tag_bind("btn_volver", "<Button-1>", on_click_volver)
    canvas.tag_bind("btn_volver", "<Enter>", lambda e: canvas.config(cursor="hand2"))
    canvas.tag_bind("btn_volver", "<Leave>", lambda e: canvas.config(cursor=""))

    ventana.mainloop()