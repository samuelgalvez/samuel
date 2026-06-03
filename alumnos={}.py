alumnos={}


while True:
    print("----menu----")
    print("""
    1. Agregar alumno
    2. Mostrar alumnos
    3. Ver promedios
    4. Mejor alumno
    5. Cantidad de aprobados
    6. Salir""")

    while True:
        try:
            op= int(input("ingrese una opcion: "))
            break
        except ValueError:
            print("debe ingresar un numero de las opciones validas!!!!")
    if op ==1:
        print("")
            
        

