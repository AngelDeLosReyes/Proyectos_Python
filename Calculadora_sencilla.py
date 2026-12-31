# Calculadora sencilla

# creando las funciones principales para + - * /

# funcion suma
def sumar(a, b):
    return f"{a} + {b} = {a + b}"

# funcion resta
def restar(a, b):
    return f"{a} - {b} = {a - b}"

# funcion multiplicacion
def multiplicar(a, b):
    return f"{a} x {b} = {a * b}"

# funcion division
def dividir(a, b):
    if b != 0:
        return f"{a} / {b} = {a / b}"
    else:
        return "Error, no se puede dividir entre 0, es primaria básica"

# CUERPO DE PROGRAMA
print("BIENVENIDO A SU CALCULADORA SUPER HYPER MEGA SENCILLA!!!")

while True:
    operador = input("\nIngrese un operador (+, -, *, /) o escriba 'salir' para terminar: ").strip().lower()
    
    if operador == "salir":
        print("Cerrando calculadora... ¡Hasta luego!")
        break
    
    if operador in ["+", "-", "*", "/"]:
        try:
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
        except ValueError:
            print("Error: Debes ingresar únicamente números válidos, no letras ni símbolos.")
            continue
        
        if operador == "+":
            print(sumar(a, b))
        elif operador == "-":
            print(restar(a, b))
        elif operador == "*":
            print(multiplicar(a, b))
        elif operador == "/":
            print(dividir(a, b))
    else:
        print("Operador no válido. Intente nuevamente con +, -, *, / o 'salir'.")
