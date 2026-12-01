# INTEGRANTES
# LAYME RODAS DANIEL LEONCIO 
# MAMANI TIRADO ALEX

import os

alfabeto = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def descifrar_congruencias(listaCifrado):
    x_sistema = 333
    mensajeDescifrado = ""
    for C in listaCifrado:
        M = C - x_sistema
        if 0 <= M < len(alfabeto):
            mensajeDescifrado += alfabeto[M]
    print("Pregunta 2")        
    print("Mensaje descifrado:", mensajeDescifrado)
    print()

# ----------------------------------------------

primos = [
    881404623576641, 983805296061331, 724865906723201, 183545988091223, 487690648866877,
    651265151732089, 121113367558867, 364875433309423, 182850307911343, 657304348014407,
    230854304049283, 573402081616921, 361625903730979, 974697692277137, 478500735267323,
    285263001358327, 999639160713131, 741331181276053, 663031367461691, 293872822019671
]

mensajeCifradoHex = [
    '0x2c0a16bfd94e95d4bf1573d87', '0x14480f38a18af6bd67720c2c1', '0x390eaa5118bb4eb90c3839e1',
    '0x2f05b96715bb36ee0c92bf9ca', '0x1c2eb026ebf2b8ff1b6664a01', '0x1b0d04c86d49ecf6c9fb724c1',
    '0x1c2eb026ebf2b8ff1b6664a01', '0x26c61248a2f9c6a101809af12', '0x67ed849b3fa51a8d42d8cf05',
    '0x0'
]

p = primos[4]
q = primos[11]

def calcularModulo():
    return p * q

def calcularPhiEuler():
    return (p - 1) * (q - 1)

def algoritmo_euclides(a, b):
    while b != 0:
        r = a % b
        a = b
        b = r
    return a

def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

def inverso(a, m):
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError("no coprimos")
    return x % m

def generarExponente1000(phi):
    contador = 0
    for e in range(2, phi):
        if algoritmo_euclides(e, phi) == 1:
            contador += 1
            if contador == 1000:
                return e

def descifrar_rsa(elementos, clavePrivada):
    descifrado = ''
    for valor in elementos:
        if valor == 0:
            descifrado += alfabeto[0]
            continue
        m = pow(valor, clavePrivada[0], clavePrivada[1])
        if 0 <= m < len(alfabeto):
            descifrado += alfabeto[m]
        else:
            descifrado += '?'
    return descifrado



os.system('cls' if os.name == 'nt' else 'clear')

cifrado_p2 = [351, 337, 339, 353, 346, 336, 347, 348, 333, 350, 335, 341, 333, 344, 335, 350, 341, 348, 352, 347]
descifrar_congruencias(cifrado_p2)

modulo = calcularModulo()
phiEuler = calcularPhiEuler()
exponente = generarExponente1000(phiEuler)

clavePublica = (exponente, modulo)
clavePrivada = (inverso(exponente, phiEuler), modulo)

print("Pregunta 3")
print("3.a Primos seleccionados:")
print("    p =", p)
print("    q =", q)
print("    Módulo n =", modulo)
print("3.b Exponente público N° 1000 (e):", exponente)
print("    Clave Privada :", clavePrivada)

mensajeCifradoInt = [int(x, 16) for x in mensajeCifradoHex]

texto_plano = descifrar_rsa(mensajeCifradoInt, clavePrivada)
print("3.c Mensaje descifrado en texto plano:", texto_plano)