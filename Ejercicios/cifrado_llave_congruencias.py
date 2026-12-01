import os

alfabeto = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def cifrar(mensaje):
    listaCifrado = []
    for caracter in mensaje:
        if caracter in alfabeto:
            M = alfabeto.index(caracter)
            C = (M + 84) % 99
            listaCifrado.append(C)
    #print("Cifrado: ",listaCifrado)
    return listaCifrado

def descifrar(listaCifrado):
    mensajeDescifrado = ""
    for C in listaCifrado:
        M1 = (C - 3) % 7
        M2 = (C - 2) % 11
        M3 = (C - 4) % 13
        #print(M1," - ",M2)
        for i in range(99):
            if i % 11 == M1 and i % 9 == M2:
                mensajeDescifrado += alfabeto[i]
                break
    print("Mensaje descifrado: ",mensajeDescifrado)


os.system("cls")
mensaje = input("Mensaje a cifrar: ")
cifrado = cifrar(mensaje.upper())
descifrar(cifrado)
