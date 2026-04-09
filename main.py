#Ejercicio 1
nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
    print("Error, por favor solo utilice letras.")
    nombre = input("Ingrese su nombre: ")

productos = input("Indique la cantidad de productos a comprar: ")
while not productos.isdigit() or int(productos)==0:
    print("Error, por favor solo utilice numeros positivos.")
    productos = input("Indique la cantidad de productos a comprar: ")

productos = int(productos)
total_sin_descuento = 0
total_con_descuento = 0

for i in range(productos):
    print(f"Producto {i+1}")

    precio = input("Ingrese precio: ")
    while not precio.isdigit() or int(precio)==0 :
        print("Error, por favor utilice solo números enteros")
        precio = input("Ingrese precio: ")
    precio = int(precio)

    total_sin_descuento += precio

    descuento = input("¿Tiene descuento? (S/N): ")
    while descuento.lower() not in ["s", "n"]:
        print("Error, por favor ingrese S o N")
        descuento = input("¿Tiene descuento? (S/N): ")

    if descuento.lower() == "s":
        precio_desc = precio * 0.9
    else:
        precio_desc = precio

    total_con_descuento += precio_desc

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / productos

print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento}")
print(f"Ahorro total: ${ahorro}")
print(f"Promedio por producto: ${promedio:.2f}")
    
#Ejercicio 2

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3 and not acceso:
    print(f"Intento {intentos+1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada")

while acceso:
    print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.")
        continue

    if opcion == 1:
        print("Inscripto")

    elif opcion == 2:
        nueva = input("Nueva clave: ")

        if len(nueva) < 6:
            print("Error: mínimo 6 caracteres.")
        else:
            confirmar = input("Confirmar clave: ")
            if nueva == confirmar:
                clave_correcta = nueva
                print("Clave actualizada.")
            else:
                print("Error: no coinciden.")

    elif opcion == 3:
        print("Buen trabajo")

    elif opcion == 4:
        print("Saliendo...")
        break

#Ejercicio 3
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""
operador = input("Nombre del operador: ")
while not operador.isalpha():
    print("Error: solo letras")
    operador = input("Ingrese su nombre: ")
while True:
    print("\n1) Reservar \n2) Cancelar \n3) Ver agenda \n4) Resumen \n5) Salir")
    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número")
        continue

    opcion = int(opcion)
    if opcion==1:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while dia!="1" and dia!="2":
            print("Error")
            dia = input("Día (1=Lunes, 2=Martes): ")
        nombre = input("Nombre del paciente: ")
        while not nombre.isalpha():
            print("Error")
            nombre=input("Nombre del paciente: ")
        if dia=="1":
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Paciente ya tiene turno")
            elif lunes1== "":
                lunes1=nombre
            elif lunes2=="":
                lunes2=nombre
            elif lunes3=="":
                lunes3=nombre
            elif lunes4=="":
                lunes4=nombre
            else:
                print("No hay turnos disponibles para este dia.")
        elif dia=="2":
            if nombre==martes1 or nombre==martes2 or nombre==martes3:
                print("Paciente ya tiene turno")
            elif martes1=="":
                martes1=nombre
            elif martes2=="":
                martes2=nombre
            elif martes3=="":
                martes3=nombre
            else:
                print("No hay turnos disponibles para este dia.")
    elif opcion ==2:
        dia = input("Dia (1=Lunes, 2=Martes): ")
        while dia !="1" and dia != "2":
            print("Error")
            dia = input("Dia (1=Lunes, 2=Martes): ")
        nombre = input("Nombre del paciente: ")
        while not nombre.isalpha():
            print("Error")
            nombre=input("Nombre del paciente: ")
        if dia == "1":
            if nombre == lunes1:
                lunes1 = ""
            elif nombre == lunes2:
                lunes2 = ""
            elif nombre == lunes3:
                lunes3 = ""
            elif nombre == lunes4:
                lunes4 = ""
            else:
                print("El paciente no tiene turno para el lunes.")
        elif dia == "2":
            if nombre == martes1:
                martes1 = ""
            elif nombre == martes2:
                martes2 = ""
            elif nombre == martes3:
                martes3 = ""
            else:
                print("El paciente no tiene turno para el martes")
    elif opcion == 3:
        dia = input("Dia (1=Lunes, 2=Martes): ")
        while dia != "1" and dia != "2":
            print("Error")
            dia = input("Dia (1=Lunes, 2=Martes): ")
        if dia == "1":
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno3 :", lunes3 if lunes3 != "" else "(libre)")
            print("Turno4 :", lunes4 if lunes4 != "" else "(libre)")
        elif dia =="2":
            print("Turno  1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")
    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0
        disponibles_lunes = 0
        disponibles_martes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes +=1
        if lunes4 != "":
            ocupados_lunes +=1
        if martes1 != "":
            ocupados_martes +=1
        if martes2 != "":
            ocupados_martes +=1
        if martes3 != "":
            ocupados_martes +=1
        if lunes1 == "":
            disponibles_lunes +=1
        if lunes2 == "":
            disponibles_lunes +=1
        if lunes3 == "":
            disponibles_lunes +=1
        if lunes4 == "":
            disponibles_lunes +=1
        if martes1 == "":
            disponibles_martes +=1
        if martes2 == "":
            disponibles_martes +=1
        if martes3 == "":
            disponibles_martes +=1

        print(f"El dia lunes hay {disponibles_lunes} turnos disponibles y {ocupados_lunes} turnos ocupados")
        print(f"El dia martes hay {disponibles_martes} turnos disponibles y {ocupados_martes} turnos ocupados")
        if disponibles_lunes < disponibles_martes:
            print("El dia martes es el dia con mas turnos disponibles")
        elif disponibles_lunes > disponibles_martes:
            print("El dia lunes es el dia con mas turnos disponibles")
        else:
            print("Queda la misma cantidad de turnos en ambos dias.")
    elif opcion == 5:
        break

        
#Ejercicio 4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

agente= input("Nombre del agente: ")
while not agente.isalpha():
    print("Error, por favor solo utilice letras")
    agente =input("Nombre del agente: ")
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print(f"Energía: {energia} - tiempo: {tiempo} - cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(" 1)Forzar cerradura (costo: -20 energía, -2 tiempo)")
    print(" 2)Hackear panel (costo: -10 energía, -3 tiempo)")
    print(" 3)Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)")
    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion)< 1 or int(opcion) >3:
        print("Eror")
        opcion = input("Opcion: ")
    opcion = int(opcion)

    if opcion == 1:
        racha_forzar += 1
        if racha_forzar == 3:
            energia -=20
            tiempo -= 2
            alarma = True
            print(" La cerradura se bloqueo, alarma activada.")
        else:
            if energia < 40:
                numero = input("Riesgo de alarma, elija un numero del 1 al 3: ")
                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    print("Error")
                    numero = input("Riesgo de alarma, elija un numero del 1 al 3: ")
                if int(numero) == 3:
                    alarma = True
            energia-=20
            tiempo-=2

            if not alarma:
                cerraduras_abiertas += 1
                print("Abriste una cerradura!!!")
                    
    elif opcion == 2:
        racha_forzar = 0
        energia -= 10
        tiempo -= 3
        for i in range(4):
            print(f"paso {i+1} completado")
            codigo_parcial += "M"
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrio una cerradura automaticamente durante el hackeo.")
    elif opcion == 3:
        racha_forzar = 0
        energia +=15
        if energia >100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
    else:
        print("Esta opción no es valida")
        continue
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Perdiste! La alarma ha sido activada")
        break
if cerraduras_abiertas == 3:
    print("Victoria!!! la boveda fue abierta a tiempo")
elif energia <= 0 or tiempo <= 0:
    print("Derrota :( no pudiste abrir la boveda")

#Ejercicio 5

import random
nombre_gladiador=input("Ingrese el nombre del gladiador: ")

while nombre_gladiador=="" or not nombre_gladiador.isalpha():
    print("Error: Solo se permiten letras")
    nombre_gladiador=input("Ingrese el nombre del gladiador: ")

nombre_gladiador=nombre_gladiador.capitalize()

vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3 
danio_base_gladiador = 15 
danio_base_enemigo = 12
turno_gladiador=True

while vida_gladiador>0 and vida_enemigo>0:
    if turno_gladiador:
        print(f"La vida de {nombre_gladiador} es {vida_gladiador}")
        print(f"La vida del enemigo es {vida_enemigo}")
        print(f"Cantidad de pociones de cura disponibles {pociones_vida}")
        while True:
            opcion=input('''
                Indique la accion a realizar:
                1)Ataque pesado
                2)Ataque por rafaga
                3)Curar
                ''')
            while opcion=="" or not opcion.isdigit():
                print("Error: Solo se permiten numeros")
                opcion=input('''
                Indique la accion a realizar:
                1)Ataque pesado
                2)Ataque por rafaga
                3)Curar
                ''')
            opcion=int(opcion)
            match opcion:
                case 1:
                    if vida_enemigo<20:
                        vida_enemigo=vida_enemigo-1.5*danio_base_gladiador
                        print(f"Atacaste al enemigo por {1.5*danio_base_gladiador} puntos de daño")
                    else:
                        vida_enemigo=vida_enemigo-danio_base_gladiador
                        print(f"Atacaste al enemigo por {danio_base_gladiador} puntos de daño")
                    turno_gladiador=False
                    break
                case 2:
                    rafaga=random.randint(1,4)
                    for _ in range(rafaga):
                        vida_enemigo-=5
                        print("> Golpe conectado por 5 de daño")
                    turno_gladiador=False
                    break
                case 3:
                    if pociones_vida>0:
                        vida_gladiador=vida_gladiador+30
                        pociones_vida-=1
                        print(f"Te curaste, tu vida sube a {vida_gladiador}")
                        print(f"Las pociones de cura quedan en {pociones_vida} pociones restantes.")
                    else:
                        print("No dispone de mas pociones de vida")
                        print("Pierdes el turno")
                    turno_gladiador=False
                    break
                case _:
                    print("La opcion ingresada no es valida")
                    print("Intente de nuevo")
    else:
        print("Turno de ataque del enemigo!!")
        vida_gladiador=vida_gladiador-danio_base_enemigo
        print("¡El enemigo te atacó por 12 puntos de daño!")
        turno_gladiador=True

if vida_gladiador>0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
else:
    print(f"DERROTA. Has caído en combate.")

