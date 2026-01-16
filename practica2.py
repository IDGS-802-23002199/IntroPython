'''
crear un programa que tenga un menú con las siguientes opciones:
1. Suma
2. Resta
3. Multiplicación
4. División
5. Salir
Cada opción debe ser una función diferente
'''

a = 0
b = 0
o = 0

def menú():
    print("1. Suma" \
    "2. Resta" \
    "3. Multiplicación" \
    "4. División" \
    "5. Salir")
    o = input("Enter an option: ")
    if o == "1":
        suma()
    if o == "2":
        resta()
    if o == "3":
        multiplicacion()
    if o == "4":
        division()
    if o == "5":
        cerrar()

def suma():
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    print(a+b)
    return menú()

def resta():
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    print(a-b)
    return menú()

def multiplicacion():
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    print(a*b)
    return menú()

def division():
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    print(a/b)
    return menú()

def cerrar():
    return

if __name__ == "__main__":
    menú()
    