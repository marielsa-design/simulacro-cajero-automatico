print("#" * 30)
print("Simulador de Cajero Automático")
print("#" * 30)


print("Bienvenido")

usuario = input("Tu usuario es: ")
contraseña = input("Tu contraseña es: ")

if usuario == "Carlos" and contraseña == "123":
    print("Acceso concedido")

    saldo = 1000

    num_operaciones = int(input("¿Cuántas operaciones desea realizar?: "))

    for i in range(num_operaciones):
        print(f"\n ### Operación {i + 1} ### ")
        print("1 -> Consultar saldo")
        print("2 -> Retirar dinero")
        print("3 -> Depositar dinero")

        opcion = int(input("Elija una opción: "))

        # Opcion 1: Consultar saldo
        if opcion == 1:
            print(f"Su saldo actual es ${saldo}")

        # Opcion 2: Retirar dinero
        elif opcion == 2:
            while True:
                monto = float(input("Ingrese el monto a retirar: $"))

                if monto < 0:
                    print("El monto no puede ser negativo. Intente de nuevo.")
                else:
                    break
            if monto > saldo:
                print("Fondos insuficientes.")
                break
            else:
                saldo -= monto
                print(f"Retiro exitoso. Nuevo saldo: ${saldo}")
                break

        # Opcion 3: Depositar dinero
        elif opcion == 3:
            while True: 
                monto = float(input("Ingrese el monto a depositar: $"))
                if monto < 0:
                    print("El monto no puede ser negativo. Intente de nuevo.")
                else:
                    break
            saldo += monto 
            print(f"Deposito exitoso. Nuevo saldo: ${saldo}")
        
        # Opcion inválida
        else:
            print("Opción inválida.")

print("\n" + "=" * 40)
print("Gracias por usar el cajero automático")
print("=" * 40)