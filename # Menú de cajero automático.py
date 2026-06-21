# Menú de cajero automático

saldo = 1000

while True
    print("\n1. Consultar saldo")
    print("2. Depositar")
    print("3. Retirar")
    print("4. Salir")

opcion = input("Elige una opción: ")

if opcion == "1":
    print("Saldo:", saldo)
elif opcion == "2":
    deposito = float(input("Cantidad a depositar:"))
    saldo += deposito
elif opcion == "3":
        retiro = float(input("Cantidad a retirar: "))
        if retiro <= saldo:
            saldo -= retiro
        else:
            print("Saldo insuficiente")
elif opcion == "4":
        print("Gracias por usar el cajero")
        break
else:
        print("Opción no válida")
