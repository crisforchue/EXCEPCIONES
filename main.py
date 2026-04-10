"""
EJERCICIO: EXCEPCIONES 
NOMBRE, MATRICULA: CRISTINA FORCHUE MARTICH - 23-0865
PROFESOR: JOERLYN MARIANO UREÑA MORFE
"""

## EXCEPCIONES HECHAS 

class SaldoInsuficienteError(Exception):
    ##no hay suficiente saldo para retirar
    def __init__(self, saldo, monto):
        super().__init__("Saldo insuficiente"
        )
        self.saldo = saldo
        self.monto = monto


class MontoInvalidoError(Exception):
    ## monto 0 o negativo
    def __init__(self, monto, operacion):
        super().__init__(
            f"Monto invalido para '{operacion}': ${monto:.2f}"
        )


## MAIN CLASS

class CuentaBancaria:
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        if saldo_inicial < 0:
            raise MontoInvalidoError(saldo_inicial, "saldo_inicial")
        self.titular = titular
        self._saldo = saldo_inicial

    def depositar(self, monto: float) -> None:
        ##agregar dinero a la cuenta 
        if monto <= 0:
            raise MontoInvalidoError(monto, "depositar")
        self._saldo += monto
        print(f"  [+] Deposito de ${monto:.2f} exitoso. Saldo: ${self._saldo:.2f}")

    def retirar(self, monto: float) -> None:
        #retirar dinero 
        if monto <= 0:
            raise MontoInvalidoError(monto, "retirar")
        if monto > self._saldo:
            raise SaldoInsuficienteError(self._saldo, monto)
        self._saldo -= monto
        print(f"  [-] Retiro de ${monto:.2f} exitoso. Saldo: ${self._saldo:.2f}")

    def ver_saldo(self) -> float:
        ##devuelve el saldo actual
        return self._saldo

    def __str__(self):
        return f"Cuenta de {self.titular} | Saldo: ${self._saldo:.2f}"


## PRUEBAS


if __name__ == "__main__":

    cuenta = CuentaBancaria("Joerlyn Morfe", saldo_inicial=100.0)
    print(f"\n{cuenta}")

    ## caso #1
    print("CASO 1: Operaciones validas")
    try:
        cuenta.depositar(50.0)
        cuenta.retirar(30.0)
        print(f"  Saldo final: ${cuenta.ver_saldo():.2f}")
    except (SaldoInsuficienteError, MontoInvalidoError) as e:
        print(f"  ERROR: {e}")

    ## caso #2
    print("CASO 2: Retiro con saldo insuficiente")
    try:
        cuenta.retirar(999.0)
    except SaldoInsuficienteError as e:
        print(f"  ERROR → {e}")

    ## caso #3
    print("CASO 3: Deposito con monto negativo")
    try:
        cuenta.depositar(-69.0)
    except MontoInvalidoError as e:
        print(f"  ERROR → {e}")

    ## caso #4
    print("CASO 4: Retiro con monto cero")
    try:
        cuenta.retirar(0)
    except MontoInvalidoError as e:
        print(f"  ERROR → {e}")

    ## caso #5
    print("CASO 5: Uso de finally")
    try:
        cuenta.retirar(500.0)
    except SaldoInsuficienteError as e:
        print(f"  ERROR → {e}")
    finally:
        print(f"  (finally) Saldo intacto: ${cuenta.ver_saldo():.2f}")

    ##  RESUMEN ## 
    print("RESUMEN FINAL")
    print(f"  {cuenta}")