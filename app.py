
def leer_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("⚠️ ALERTA: Solo se aceptan números.")

