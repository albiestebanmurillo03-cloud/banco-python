from tkinter import *
from base_datos import consultar_movimientos

def ventana_movimientos(nueva, cuenta):

    nueva.destroy()

    ventana = Tk()
    ventana.geometry("500x650")
    ventana.title("AURELIUS BANK")
    ventana.resizable(False, False)
    ventana.configure(bg="#151515")

    dorado = "#D4AF37"
    blanco = "#FFFFFF"
    gris = "#2B2D2F"
    fondo = "#151515"

    canvas = Canvas(ventana, width=500, height=650, bg=fondo, highlightthickness=0)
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

    # -------- ENCABEZADO --------
    canvas.create_text(250, 35, text="AURELIUS BANK", fill=dorado, font=("Arial", 14, "bold"))
    canvas.create_text(250, 90, text="Movimientos", fill=blanco, font=("Arial", 24, "bold"))

    # -------- TARJETA PRINCIPAL --------
    rectangulo_redondeado(30, 130, 470, 520, radio=20, fill=gris, outline=dorado, width=2)

    canvas.create_text(55, 160, text="HISTORIAL DE OPERACIONES", fill=dorado, font=("Arial", 11, "bold"), anchor="w")

    # -------- LISTA DE MOVIMIENTOS --------
    lista = Listbox(
        ventana,
        bg="#1E1E1E",
        fg=blanco,
        font=("Arial", 10),
        relief="flat",
        selectbackground=dorado,
        selectforeground="#000000",
        activestyle="none",
        bd=0,
        highlightthickness=0
    )
    canvas.create_window(250, 340, window=lista, width=400, height=300)

    # -------- MOSTRAR MOVIMIENTOS REALES --------
    def actualizar_movimientos():
        lista.delete(0, END)

        # Traemos los movimientos reales del usuario desde el CSV
        movimientos = consultar_movimientos(cuenta["id"])

        if len(movimientos) == 0:
            lista.insert(END, "  No tienes movimientos registrados")
        else:
            # Mostramos del más reciente al más antiguo
            for movimiento in reversed(movimientos):
                fecha = movimiento["fecha"]
                tipo = movimiento["tipo"]
                descripcion = movimiento["descripcion"]
                cantidad = float(movimiento["cantidad"])

                # Formatear la cantidad
                if cantidad < 0:
                    cantidad_texto = f"-${abs(cantidad):,.0f}".replace(",", ".")
                else:
                    cantidad_texto = f"+${cantidad:,.0f}".replace(",", ".")

                texto = f"  {tipo}  |  {cantidad_texto}  |  {fecha}"
                lista.insert(END, texto)

                # También mostramos la descripción en la siguiente línea (opcional)
                if descripcion:
                    lista.insert(END, f"     → {descripcion}")
                    lista.insert(END, "")  # espacio

    # -------- BOTÓN ACTUALIZAR --------
    id_actualizar = rectangulo_redondeado(150, 550, 350, 600, radio=15, fill=dorado)
    texto_actualizar = canvas.create_text(250, 575, text="ACTUALIZAR", fill="#000000", font=("Arial", 12, "bold"))

    canvas.itemconfig(id_actualizar, tags="btn_actualizar")
    canvas.itemconfig(texto_actualizar, tags="btn_actualizar")

    def on_enter_actualizar(e):
        canvas.itemconfig(id_actualizar, fill="#E8C547")

    def on_leave_actualizar(e):
        canvas.itemconfig(id_actualizar, fill=dorado)

    def on_click_actualizar(e):
        canvas.itemconfig(id_actualizar, fill="#C9A227")
        actualizar_movimientos()
        canvas.after(150, lambda: canvas.itemconfig(id_actualizar, fill=dorado))

    canvas.tag_bind("btn_actualizar", "<Enter>", on_enter_actualizar)
    canvas.tag_bind("btn_actualizar", "<Leave>", on_leave_actualizar)
    canvas.tag_bind("btn_actualizar", "<Button-1>", on_click_actualizar)
    canvas.tag_bind("btn_actualizar", "<Enter>", lambda e: canvas.config(cursor="hand2"))
    canvas.tag_bind("btn_actualizar", "<Leave>", lambda e: canvas.config(cursor=""))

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

    # Cargar los movimientos al abrir la ventana
    actualizar_movimientos()
    ventana.mainloop()