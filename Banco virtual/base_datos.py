import csv
import os
import secrets
import hashlib
from datetime import datetime

# -------- RUTAS --------
CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_USUARIOS = os.path.join(CARPETA, "usuarios.csv")
ARCHIVO_MOVIMIENTOS = os.path.join(CARPETA, "movimientos.csv")


# -------- CREAR ARCHIVOS SI NO EXISTEN --------
def preparar_archivos():
    if not os.path.exists(ARCHIVO_USUARIOS):
        with open(ARCHIVO_USUARIOS, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow([
                "id", "nombre", "documento", "usuario", "correo", "telefono",
                "salt", "contrasena_hash", "saldo", "ahorros",
                "tarjeta_demo", "fecha_creacion", "estado"
            ])

    if not os.path.exists(ARCHIVO_MOVIMIENTOS):
        with open(ARCHIVO_MOVIMIENTOS, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow([
                "usuario_id", "fecha", "tipo", "descripcion", "cantidad", "saldo_resultante"
            ])


# -------- LEER / GUARDAR USUARIOS --------
def leer_usuarios():
    preparar_archivos()
    with open(ARCHIVO_USUARIOS, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def guardar_usuarios(usuarios):
    with open(ARCHIVO_USUARIOS, "w", newline="", encoding="utf-8") as f:
        campos = [
            "id", "nombre", "documento", "usuario", "correo", "telefono",
            "salt", "contrasena_hash", "saldo", "ahorros",
            "tarjeta_demo", "fecha_creacion", "estado"
        ]
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(usuarios)


# -------- HASH DE CONTRASEÑA --------
def crear_hash(contrasena, salt):
    resultado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    )
    return resultado.hex()


# -------- BUSCAR USUARIO --------
def buscar_usuario(nombre_usuario):
    for usuario in leer_usuarios():
        if usuario["usuario"].lower() == nombre_usuario.lower():
            return usuario
    return None


def buscar_usuario_por_id(usuario_id):
    for usuario in leer_usuarios():
        if usuario["id"] == str(usuario_id):
            return usuario
    return None


# -------- CREAR CUENTA (mejorada) --------
def crear_cuenta(nombre, documento, usuario, contrasena, correo="", telefono=""):
    if buscar_usuario(usuario):
        return False, "Ese nombre de usuario ya existe"

    if not nombre or not documento or not usuario or not contrasena:
        return False, "Completa todos los campos obligatorios"

    usuarios = leer_usuarios()
    nuevo_id = str(len(usuarios) + 1)
    salt = secrets.token_hex(16)
    contrasena_hash = crear_hash(contrasena, salt)
    tarjeta_demo = "AUR-" + secrets.token_hex(4).upper()
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    nueva_cuenta = {
        "id": nuevo_id,
        "nombre": nombre,
        "documento": documento,
        "usuario": usuario,
        "correo": correo,
        "telefono": telefono,
        "salt": salt,
        "contrasena_hash": contrasena_hash,
        "saldo": "1500000",          # Saldo inicial
        "ahorros": "0",
        "tarjeta_demo": tarjeta_demo,
        "fecha_creacion": fecha,
        "estado": "activo"
    }

    usuarios.append(nueva_cuenta)
    guardar_usuarios(usuarios)
    return True, "Cuenta creada correctamente"


# -------- INICIAR SESIÓN --------
def iniciar_sesion(usuario, contrasena):
    cuenta = buscar_usuario(usuario)
    if cuenta is None:
        return None

    if cuenta["estado"] != "activo":
        return None

    hash_ingresado = crear_hash(contrasena, cuenta["salt"])
    if hash_ingresado == cuenta["contrasena_hash"]:
        return cuenta
    return None


# -------- CAMBIAR CONTRASEÑA --------
def cambiar_contrasena(usuario, nueva_contrasena):
    usuarios = leer_usuarios()
    for cuenta in usuarios:
        if cuenta["usuario"].lower() == usuario.lower():
            salt = secrets.token_hex(16)
            cuenta["salt"] = salt
            cuenta["contrasena_hash"] = crear_hash(nueva_contrasena, salt)
            guardar_usuarios(usuarios)
            return True
    return False


# -------- ACTUALIZAR SALDO PRINCIPAL --------
def actualizar_saldo(usuario_id, cantidad):
    usuarios = leer_usuarios()
    for cuenta in usuarios:
        if cuenta["id"] == str(usuario_id):
            nuevo_saldo = float(cuenta["saldo"]) + cantidad
            if nuevo_saldo < 0:
                return False
            cuenta["saldo"] = str(round(nuevo_saldo, 2))
            guardar_usuarios(usuarios)
            return True
    return False


# -------- ACTUALIZAR AHORROS --------
def actualizar_ahorros(usuario_id, cantidad):
    usuarios = leer_usuarios()
    for cuenta in usuarios:
        if cuenta["id"] == str(usuario_id):
            nuevo_ahorro = float(cuenta["ahorros"]) + cantidad
            if nuevo_ahorro < 0:
                return False
            cuenta["ahorros"] = str(round(nuevo_ahorro, 2))
            guardar_usuarios(usuarios)
            return True
    return False


# -------- REGISTRAR MOVIMIENTO --------
def registrar_movimiento(usuario_id, tipo, descripcion, cantidad, saldo_resultante=0):
    preparar_archivos()
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with open(ARCHIVO_MOVIMIENTOS, "a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow([
            usuario_id,
            fecha,
            tipo,
            descripcion,
            cantidad,
            saldo_resultante
        ])


# -------- CONSULTAR MOVIMIENTOS --------
def consultar_movimientos(usuario_id):
    preparar_archivos()
    resultado = []
    with open(ARCHIVO_MOVIMIENTOS, "r", newline="", encoding="utf-8") as f:
        for movimiento in csv.DictReader(f):
            if movimiento["usuario_id"] == str(usuario_id):
                resultado.append(movimiento)
    return resultado


# -------- OBTENER SALDOS --------
def obtener_saldos(usuario_id):
    cuenta = buscar_usuario_por_id(usuario_id)
    if cuenta:
        return {
            "saldo": float(cuenta["saldo"]),
            "ahorros": float(cuenta["ahorros"])
        }
    return None


# -------- OBTENER TARJETA --------
def obtener_tarjeta(usuario_id):
    cuenta = buscar_usuario_por_id(usuario_id)
    if cuenta:
        return cuenta["tarjeta_demo"]
    return None


# -------- TRANSFERENCIA REAL (NUEVA) --------
def realizar_transferencia(usuario_id, celular_destino, valor, mensaje=""):
    """
    Descuenta del saldo del usuario y registra el movimiento.
    (En esta versión no busca otro usuario real, solo simula el destino)
    """
    saldos = obtener_saldos(usuario_id)
    if not saldos:
        return False, "Usuario no encontrado"

    if valor <= 0:
        return False, "El valor debe ser mayor a 0"

    if saldos["saldo"] < valor:
        return False, "Saldo insuficiente"

    # Descontar del saldo
    exito = actualizar_saldo(usuario_id, -valor)
    if not exito:
        return False, "Error al actualizar el saldo"

    # Nuevo saldo después de la transferencia
    nuevo_saldo = saldos["saldo"] - valor

    # Registrar movimiento
    descripcion = f"Transferencia a {celular_destino}"
    if mensaje:
        descripcion += f" | {mensaje}"

    registrar_movimiento(
        usuario_id,
        "TRANSFERENCIA",
        descripcion,
        -valor,
        nuevo_saldo
    )

    return True, "Transferencia realizada correctamente"


# -------- PREPARAR AL INICIAR --------
preparar_archivos()