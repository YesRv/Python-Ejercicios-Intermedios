## 13. Cafetería: descuento por consumo
#Registrar varios pedidos en una cafetería hasta que el usuario escriba 
#“salir”. 

## productos

# PRECIOS
cafe = 4000
capuchino = 7000
pastel = 6000

# CONTADORES Y ACUMULADORES
clientes_atendidos = 0
total_dia = 0

while True:
    print("\n--- CAFETERIA ---")
    print("Escriba 'salir' para finalizar el programa")

    entrada = input("Ingrese el nombre del cliente: ").strip()

    if entrada.lower() == "salir":
        break

    nombre_cliente = entrada.title()

    # IMPORTANTE: iniciar el total del cliente
    total_cliente = 0

    while True:
        print("\nMENU DE PRODUCTOS")
        print("1. Cafe")
        print("2. Capuchino")
        print("3. Pastel")
        print("4. Finalizar pedido")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            cantidad = int(input("Ingrese la cantidad de cafes: "))
            if cantidad <= 0:
                print ("Ingrese otro valor")
            else:
                subtotal = cantidad * cafe
                total_cliente = total_cliente + subtotal
                print(f"Se agregaron {cantidad} cafe(s). Subtotal: {subtotal}")

        elif opcion == "2":
            cantidad = int(input("Ingrese la cantidad de capuchinos: "))
            if cantidad <= 0:
                print ("Ingrese otro valor")
            else:
                subtotal = cantidad * capuchino
                total_cliente = total_cliente + subtotal
                print(f"Se agregaron {cantidad} capuchino(s). Subtotal: {subtotal}")

        elif opcion == "3":
            cantidad = int(input("Ingrese la cantidad de pasteles: "))
            if cantidad <= 0:
                print ("Ingrese otro valor")
            else:
                subtotal = cantidad * pastel
                total_cliente = total_cliente + subtotal
                print(f"Se agregaron {cantidad} pastel(es). Subtotal: {subtotal}")

        elif opcion == "4":
            break

        else:
            print("Opcion invalida. Intente de nuevo.")

    # APLICAR DESCUENTO SI SUPERA 20000
    if total_cliente > 20000:
        descuento = total_cliente * 0.10
    else:
        descuento = 0

    total_pagar = total_cliente - descuento

    # MOSTRAR RESUMEN DEL CLIENTE
    print("\n--- RESUMEN DEL CLIENTE ---")
    print("Cliente:", nombre_cliente)
    print("Total de compra:", total_cliente)
    print("Descuento:", descuento)
    print("Total a pagar:", total_pagar)

    # ACUMULAR TOTAL DEL DIA
    total_dia = total_dia + total_pagar

    # CONTAR CLIENTES ATENDIDOS
    clientes_atendidos +=1

# MOSTRAR TOTAL FINAL DEL DIA
print("\n--- CIERRE DEL DIA ---")
print("Clientes atendidos:", clientes_atendidos)
print("Total acumulado del dia:", total_dia)