class TarjetaCredito:
    #bonus
    todas_las_tarjetas = []

    def __init__(self, limite_credito, intereses, saldo_pagar=0):
        self.limite_credito = limite_credito
        self.intereses = intereses
        self.saldo_pagar = saldo_pagar
        
        # bonus
        TarjetaCredito.todas_las_tarjetas.append(self)

    def compra(self, monto):
        if self.saldo_pagar + monto <= self.limite_credito:
            self.saldo_pagar += monto
        else:
            print("Tarjeta Rechazada, has alcanzado tu límite de crédito")
        return self

    def pago(self, monto):
        self.saldo_pagar -= monto
        return self

    def mostrar_info_tarjeta(self):
        print(f"Saldo a Pagar: ${self.saldo_pagar}")
        return self

    def cobrar_interes(self):
        self.saldo_pagar *= (1 + self.intereses)
        return self

    # bonus
    @classmethod
    def imprimir_todas_las_tarjetas(cls):
        print("=== INFORMACIÓN DE TODAS LAS TARJETAS ===")
        for i, tarjeta in enumerate(cls.todas_las_tarjetas, 1):
            tarjeta.mostrar_info_tarjeta()
