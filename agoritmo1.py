#este es mi primer código de python
objetivo = 17
max_intentos = 50

opcion = ""

def configuracion_administrador():
    global objetivo, max_intentos
    objetivo = int(input ("Ingrese el numero objetivo (del 1 al 50): "))
    max_intentos = int(input("Ingrese el número máximo de intetos: "))

def jugar(objetivo, max_intentos):
    intentos = 0
    while intentos < max_intentos:
            intentos += 1
            seguir = 0
            if intentos % 5 == 0 :
                while seguir != -1 and seguir != 1 :
                    seguir =int(input(f"Usted ya va en el intento N° {intentos}, ¿desea seguir intentando? (Sí: 1 // No: -1)"))
                    if seguir != -1 and seguir != 1 :
                        print ("Usted ingresó una opción incorrecta")
                    print (seguir)
            
            if seguir == -1 :
                print ("El juego ha terminado")
                opcion = 3
                break

            num = int(input("Adivine el número secreto (del 1 al 50): "))
            if num == objetivo :
                print ("Acertó")
                break
            else :
                if objetivo < num :
                    print ("El número secreto es menor")
                else :
                    print ("El número secreto es mayor")

            print (f"Te quedan {max_intentos - intentos} intentos.")

            if intentos == max_intentos :
                print (f"Se le acabaron los intentos. El número secreto era: {objetivo}")

while opcion != "3" :
    print ("Menú de opciones")
    print ("1) presionar 1 para configurar el juego")
    print ("2) presionar 2 iniciar el juego")
    print ("3) Salir del juego")

    opcion = input ("elige la opción: ")

    if opcion == "1" :
        configuracion_administrador()

    elif opcion == "2":
        jugar(objetivo, max_intentos)

    elif opcion == "3":
        print ("Gracias por jugar")
        
    else :
        print ("La opción que has ingresado no es válida")

print ("hola este codigo es de la version 3")