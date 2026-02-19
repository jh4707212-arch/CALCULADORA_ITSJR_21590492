# Version 1.2.1 - Fix Division 0
import math

def leer_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("⚠️ ALERTA: Solo se aceptan números.")

def menu():
    print("\n--- CALCULADORA ITSJR ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Dividir")
    print("4. Multiplicación")
    print("5. Salir")
    return input("Seleccione una opción: ")

# --- INICIO DE LÓGICA POR VERSIONES ---

while True:
    op = menu()
    
    if op == '1':
        # v1.0 - SUMA
        print("\n[OPERACIÓN: SUMA]")
        a = leer_numero("Primer número: ")
        b = leer_numero("Segundo número: ")
        print(f"Resultado: {a + b}")
        
    elif op == '2':
        # v1.1 - RESTA
        print("\n[OPERACIÓN: RESTA]")
        a = leer_numero("Primer número: ")
        b = leer_numero("Segundo número: ")
        print(f"Resultado: {a - b}")
        
    elif op == '3':
        # v1.2 y v1.2.1 - DIVISIÓN CON FIX
        print("\n[OPERACIÓN: DIVISIÓN]")
        a = leer_numero("Dividendo: ")
        b = leer_numero("Divisor: ")
        if b == 0:
            print("❌ Error: No se puede dividir por cero.") # Esto es el Fix v1.2.1
        else:
            print(f"Resultado: {a / b}")
            
    elif op == '4':
        # v1.3 - MULTIPLICACIÓN
        print("\n[OPERACIÓN: MULTIPLICACIÓN]")
        a = leer_numero("Primer número: ")
        b = leer_numero("Segundo número: ")
        print(f"Resultado: {a * b}")
        
    elif op == '5':
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida.")