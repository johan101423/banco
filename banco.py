def menu():
    print("menu")
    print(" 1. consultar saldo")
    print(" 2. retirar dinero")
    print(" 3. depositar dinero")
 
saldo = 1000
consultas = int(input("cuantas operaciones vas a realizar "))



for i in range (consultas):
    menu()
    operacion= input("escribe el numero de la operacion que vas a realizar: ")
    
    if operacion == "3":
        deposito = int(input("CUanto vas a depositar?"))
        saldo = saldo + deposito
        print(f"Has depositado {deposito} ")
        
        
    elif operacion == "2":
        retiro = int(input("Cuanto vas a retirar?: "))
        if retiro <= saldo:
            saldo = saldo -retiro
        else:
            
            print("saldo insuficiente")
    elif operacion == "1":
        print(f"SU saldo es de {saldo}")
    else:
        print("Invalido ")
        print("gracias por usar el banco")
        
    
        

   