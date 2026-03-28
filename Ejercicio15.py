#15. Parqueadero: control de vehículos
# Registrar 8 vehículos en un parqueadero.


# TARIFAS
tarifa_carro = 4000
tarifa_moto = 2000

# ACUMULADORES Y CONTADORES
total_recaudado = 0
cantidad_carros = 0
cantidad_motos = 0

# VARIABLES PARA EL MAYOR PAGO
mayor_pago = 0
placa_mayor = ""
tipo_mayor = ""

# CICLO PARA REGISTRAR 8 VEHICULOS
for i in range(1, 9):
    print(f"\n--- VEHICULO {i} ---")

    placa = input("Ingrese la placa del vehiculo: ").strip().upper()
    tipo = input("Ingrese el tipo (carro/moto): ").strip().lower()

    while tipo != "carro" and tipo != "moto":
        print("Tipo invalido. Ingrese solo 'carro' o 'moto'.")
        tipo = input("Ingrese el tipo (carro/moto): ").strip().lower()

    horas = int(input("Ingrese las horas parqueado: "))

    while horas <= 0:
        print("Las horas deben ser mayores a 0.")
        horas = int(input("Ingrese las horas parqueado: "))

    # CALCULAR PAGO SEGUN EL TIPO
    if tipo == "carro":
        pago = horas * tarifa_carro
        cantidad_carros = cantidad_carros + 1
    else:
        pago = horas * tarifa_moto
        cantidad_motos = cantidad_motos + 1

    # ACUMULAR TOTAL RECAUDADO
    total_recaudado = total_recaudado + pago

    # VALIDAR EL MAYOR PAGO
    if pago > mayor_pago:
        mayor_pago = pago
        placa_mayor = placa
        tipo_mayor = tipo

    # MOSTRAR RESUMEN DEL VEHICULO
    print(f"Vehiculo registrado: {placa}")
    print(f"Tipo: {tipo}")
    print(f"Horas parqueado: {horas}")
    print(f"Total a pagar: {pago}")

# RESULTADOS FINALES
print("\n--- RESUMEN FINAL DEL PARQUEADERO ---")
print("Total recaudado:", total_recaudado)
print("Cantidad de carros:", cantidad_carros)
print("Cantidad de motos:", cantidad_motos)
print("Vehiculo que pago mas:")
print("Placa:", placa_mayor)
print("Tipo:", tipo_mayor)
print("Valor pagado:", mayor_pago)