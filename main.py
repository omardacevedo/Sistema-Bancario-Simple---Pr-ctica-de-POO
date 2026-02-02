import random
import string
from cliente import Cliente


def crear_cliente():
    nombre = input("ingrese el nombre del cliente: ")
    apellido = input("Ingrese el apellido del cliente: ")
    numero_cuenta = ''.join(random.choices(string.digits, k=11))
    balance = 0
    cliente = Cliente(nombre, apellido,numero_cuenta,balance)
    return cliente

def inicio():
    nuevo = crear_cliente()
    continuar = 's'
    while continuar == 's':
        opcion = input("\nSeleccione la operación que desea realizar"
              "\n1. Depostiar dinero"
              "\n2. Retirar"
              "\n3. Consultar Saldo"
              "\ns. salir: \n")
        if opcion == '1':
            cantidad = int(input("Ingrese la cantidad a depositar: "))
            nuevo.depositar(cantidad)
            pass
        elif opcion == '2':
            cantidad = int(input("Ingrese la cantidad a retirar: "))
            nuevo.retirar(cantidad)
            pass
        elif opcion == '3':
            print(nuevo)
        elif opcion == 's':
            print("Cerrando sesión...")
            break

if __name__== "__main__":
    inicio()
