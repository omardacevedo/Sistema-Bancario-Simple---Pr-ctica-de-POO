import random, string


class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido


class Cliente(Persona):
    def __init__(self, nombre, apellido, numero_cuenta, balance):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return f"Usuario: {self.nombre} {self.apellido}, con numero de cuenta: {self.numero_cuenta} tiene en cuenta {self.balance}"

    def depositar(self, cantidad_ingreso):
        if cantidad_ingreso > 0:
            self.balance += cantidad_ingreso
            print(f"Ingreso exitoso, has ingresado ${cantidad_ingreso}")
            print(f"Saldo actual: {self.balance}")
        else:
            print("La cantidad a ingresar debe ser mayor a 0")


    def retirar(self, cantidad_retiro):
        if cantidad_retiro > self.balance:
            print(f"Saldo insuficiente, dispone de: {self.balance}, elija una cantidad diferente.")
            pass
        elif 0 < cantidad_retiro <= self.balance:
            self.balance -= cantidad_retiro
            print(f" su retiro ha sido exitoso, su nuevo saldo es {self.balance}")
        else:
            print("Ha elegido un cantidad incorrecta, revise por favor.")
