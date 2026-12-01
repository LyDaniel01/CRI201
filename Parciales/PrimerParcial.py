import base64

#Una bandera fue cifrada con XOR conun unico byte secreto. El texto cifrado esta representado en hexadecimal y esa cadena exadecimal se codifico nuevamente 
#en base 64. Solo se conserva el resultado final:

def ejercicio3():
    cadenaB64 = "MzkyODIzMmEyZTM1MjEzOTM1MzczODMzMzQzYjM0M2UzNTA1MzkzYjJhM2IyOTA1M2UzZjA1MzkzMzNjMjgzYjNlMzUyNw=="
   

#Cada byte de la bandera se transformo sumandole (modulo 256) unmismo valor secreto de un solo byte
#se tiene el resultado final en hexadecimal

def ejercicio4():
    cadenaHex = "88979e959994a0989a9286849394848a98849d9497a2"
    cadenaBytes = bytes.fromhex(cadenaHex)
    print(cadenaBytes)

ejercicio3()
ejercicio4()