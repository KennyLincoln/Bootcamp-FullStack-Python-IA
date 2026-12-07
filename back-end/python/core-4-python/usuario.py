from tarjeta_credito import TarjetaCredito


class Usuario:


    def __init__(self, nombre, apellido, email):

       self.nombre = nombre

       self.apellido = apellido

       self.email = email

       self.tarjeta = TarjetaCredito(20000, 0.015,0) #Agregamos esta línea

    def hacer_compra(self, monto):
        self.mostrar_saldo_usuario()
        print(f"Compra: {monto}")
        self.tarjeta.compra(monto)
        return self

    def pagar_tarjeta(self, monto):
        self.mostrar_saldo_usuario()
        print(f"Pago: {monto}")
        self.tarjeta.pago(monto)
        return self

    def mostrar_saldo_usuario(self):
        print(f"Usuario: {self.nombre} {self.apellido}")
        self.tarjeta.mostrar_info_tarjeta()
        return self

# Probando
usuario = Usuario(nombre='Kenny', apellido='Bugueno', email='KennyBugueno@gmail.com')

usuario.hacer_compra(15000).pagar_tarjeta(10000).mostrar_saldo_usuario()