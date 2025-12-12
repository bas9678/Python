#contar vocales
def contarVocales(cadena):
    cadena = cadena.lower()
    contador = 0
    vocales = "aeiou"
    for letra in cadena:
        if letra in vocales:
            contador += 1
    return contador
#Pruebas
print(contarVocales("texto de PRUEBa"))
