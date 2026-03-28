# ACUMULADORES POR CATEGORIA
total_alimento = 0
total_juguete = 0
total_accesorio = 0

# CICLO PARA REGISTRAR 10 VENTAS
for i in range(1, 11):
    print(f"\n--- VENTA {i} ---")

    categoria = input("Ingrese la categoria (alimento/juguete/accesorio): ").strip().lower()

    while categoria != "alimento" and categoria != "juguete" and categoria != "accesorio":
        print("Categoria invalida. Intente de nuevo.")
        categoria = input("Ingrese la categoria (alimento/juguete/accesorio): ").strip().lower()

    valor_compra = int(input("Ingrese el valor de la compra: "))

    while valor_compra <= 0:
        print("El valor debe ser mayor a 0.")
        valor_compra = int(input("Ingrese el valor de la compra: "))

    # ACUMULAR SEGUN LA CATEGORIA
    if categoria == "alimento":
        total_alimento = total_alimento + valor_compra

    elif categoria == "juguete":
        total_juguete = total_juguete + valor_compra

    else:
        total_accesorio = total_accesorio + valor_compra

# DETERMINAR LA CATEGORIA QUE GENERO MAS DINERO
if total_alimento > total_juguete and total_alimento > total_accesorio:
    categoria_mayor = "Alimento"
    mayor_venta = total_alimento

elif total_juguete > total_alimento and total_juguete > total_accesorio:
    categoria_mayor = "Juguete"
    mayor_venta = total_juguete

else:
    categoria_mayor = "Accesorio"
    mayor_venta = total_accesorio

# MOSTRAR RESULTADOS
print("\n--- RESUMEN FINAL DE VENTAS ---")
print("Total vendido en alimento:", total_alimento)
print("Total vendido en juguete:", total_juguete)
print("Total vendido en accesorio:", total_accesorio)
print("La categoria que genero mas dinero fue:", categoria_mayor)
print("Valor vendido:", mayor_venta)