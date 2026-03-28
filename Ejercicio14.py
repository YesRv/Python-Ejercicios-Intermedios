##14. Cine: control de sala
# Pedir la capacidad total de una sala de cine y luego registrar cuántas 
# personas ingresan.
## Variables
ninos = 0
adultos = 0
adulto_mayor = 0
capacidad_sala = 0
personas_sala = 0
seguir = "si"


capacidad = int(input("Ingresa la capacidad total de la sala: "))
personas_ingresadas = int(input("Ingresa cuántas personas ingresaron: "))

for i in range(1, personas_ingresadas + 1):
    print("Persona", i)
    
    edad = int(input("Ingresa la edad: "))

    if edad < 18:
        print("Clasificación: niño")
        ninos = ninos + 1

    elif edad < 60:
        print("Clasificación: adulto")
        adultos = adultos + 1

    else:
        print("Clasificación: adulto mayor")
        adulto_mayor = adulto_mayor + 1

print("RESULTADO FINAL")
print("Total de personas ingresadas:", personas_ingresadas)
print("Cantidad de niños:", ninos)
print("Cantidad de adultos:", adultos)
print("Cantidad de adultos mayores:", adulto_mayor)

if personas_ingresadas == capacidad:
    print("La sala sí se llenó")
else:
    print("La sala no se llenó")
                     

