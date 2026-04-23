class CuentaBancaria:

    def __init__(self, nombre): # inicia la creacion del objeto
        self.nombre = nombre # define el nombre del objeto como la variable "nombre"
        self.saldo = 532128 # define la cantidad de saldo

    def girar(self, monto): # define la accion girar

        if monto + 300 > self.saldo: # si (el monto elegido) + (300 pesos de comision) es mayor al saldo establecido
            print("Saldo insuficiente") # imprimir "Saldo Insuficiente"
            print("Saldo actual:", self.saldo) # imprimir "Saldo actual:" y luego decir nuestro saldo

        else: # sino
            self.saldo = self.saldo - monto - 300 # a nuestro saldo se le resta el monto elegido y los 300 pesos de comision

            print("Usted giró:", monto) # nos dice el monto girado
            print("Comisión cobrada: 300") # nos dice la comision cobrada
            print("Saldo restante:", self.saldo) # nos dice cuanto saldo nos queda
            print("\n--- Desglose ---") # \n (salto de linea) texto titulo --- Desglose ---

            self.desglose(monto) # inicia la accion desglose del monto

    def desglose(self, monto): # define las acciones que hara el desglose

 
        if monto >= 20000: # si el monto elegido es mayor o igual a 20.000
            print(monto // 20000, "x billete de $20.000") # nos divide el entero 20.000 del monto y nos dice la cantidad de billetes usados de 20.000
            monto = monto % 20000 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 10000: # si el monto elegido es mayor o igual a 10.000
            print(monto // 10000, "x billete de $10.000") # nos divide el entero 10.000 del monto y nos dice la cantidad de billetes usados de 10.000
            monto = monto % 10000 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 5000: # si el monto elegido es mayor o igual a 5.000
            print(monto // 5000, "x billete de $5.000") # nos divide el entero 5.000 del monto y nos dice la cantidad de billetes usados de 5.000
            monto = monto % 5000 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 2000: # si el monto elegido es mayor o igual a 2.000
            print(monto // 2000, "x billete de $2.000") # nos divide el entero 2.000 del monto y nos dice la cantidad de billetes usados de 2.000
            monto = monto % 2000 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 1000: # si el monto elegido es mayor o igual a 1.000
            print(monto // 1000, "x billete de $1.000") # nos divide el entero 1.000 del monto y nos dice la cantidad de billetes usados de 1.000
            monto = monto % 1000 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 500: # si el monto elegido es mayor o igual a 500
            print(monto // 500, "x moneda de $500") # nos divide el entero 500 del monto y nos dice la cantidad de monedas de 500 usadas
            monto = monto % 500 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 100: # si el monto elegido es mayor o igual a 100
            print(monto // 100, "x moneda de $100") # nos divide el entero 100 del monto y nos dice la cantidad de monedas de 100
            monto = monto % 100 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 50: # si el monto elegido es mayor o igual A 50
            print(monto // 50, "x moneda de $50") # nos divide el entero 50 del monto y nos dice la cantidad de monedas de 50 usadas
            monto = monto % 50 # nos devuelve el residuo de la division para actualizar el monto restante


        if monto >= 10: # si el monto elegido es mayor o igual A 10
            print(monto // 10, "x moneda de $10") # nos divide el entero 10 del monto y nos dice la cantidad de monedas de 10 pesos usadas SIXSEVEEEEEENNNNNNNN
            monto = monto % 10 # nos devuelve el residuo de la division para actualizar el monto restante

nombre = input("Ingrese su nombre: ") # le dice al usuario que establezca su nombre

cuenta = CuentaBancaria(nombre) # indica el nombre de la CuentaBancaria

print("\nBienvenido", nombre + ". Saldo disponible: $532128") # le da las bienvenidas al usuario y le dice el nombre + el monto establecido

opcion = 0 # le da un valor a la variable opcion

while opcion != 3: # mientras que la opcion sea distina a 3 hacer tal cosa

    print("\n=== CAJERO AUTOMATICO BANKOEZTAO ===") # \ (salto de pagina) nos da el titulo de nuestra "interfaz"
    print("1. Girar dinero") # le dice al usuario que la opcion 1 es Girar dinero
    print("2. Consultar saldo") # le dice al usuario que la opcion 2 es Consulta de Saldo
    print("3. Salir") # le dice al usuario que la opcion 3 es Salir

    opcion = int(input("Seleccione una opción: ")) # le pide al usuario que ingrese una de las opciones disponibles (pidiendole que escriba un entero (int))

    if opcion == 1: # si el usuario elige la opcion 1
        monto = int(input("Ingrese el monto a girar: ")) # del monto disponible le pide al usuario que ingrese la cantidad deseada a girar (como numero entero(int))
        cuenta.girar(monto) # inicia la accion girar monto de la cuenta

    elif opcion == 2: # si el usuario elige la opcion 1
        print(f"Saldo actual: $ {cuenta.saldo}") #imprime el saldo disponible del usuario

    elif opcion == 3: # si el usuario elige la opcion 1
        print(f"Gracias por usar nuestros servicios: {nombre}") # le dice al usuario "Gracias por usar nuestros servicios" y luego escribe su nombre

    else: # sino ocurre lo anterior definido
        print("Opción inválida") # le dice al usuario "Opcion invalida"
