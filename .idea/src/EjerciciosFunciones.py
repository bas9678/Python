#EJERCICIO 1
def saludar(nombre="", saludo="hola"):
    print()
    print(saludo,nombre)
saludar()
saludar("juan","buenas tardes")

#EJERCICIO 2
def calcular_precio(precio,/,*, iva =21):
    return float(precio + (precio*iva))
print(calcular_precio(2,iva=21))

#EJERCICIO3
def crear_usuario(nombre, email,activo=True):
    resultado=[]
    if activo==True:
        resultado.append(nombre)
        resultado.append(email)
        resultado.append("activo")
    return resultado
lista_activos = []
lista_activos.append(crear_usuario("uno","uno@com"))
lista_activos.append(crear_usuario("dos","uno@com",False))
lista_activos.append(crear_usuario("uno","uno@com"))
lista_activos.append(crear_usuario("uno","uno@com",False))
print(lista_activos)

#Ejercicio ingredientes
def make_pizza(tamanio, *args):
    print(tamanio,args)

#AREAS
def areaCirculo(r=8):
    return 3.14*r*r

def areaTriangle(b=8,h=8):
    return (b*h)/2

def areaRectangulo(l=8):
    return l*l