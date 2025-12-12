def saludar(*,nombre,saludo):
    return saludo+" "+nombre

print(saludar(nombre="juan",saludo="hola"))

def calcular_precio(precio, *,iva=21):
    return precio+(precio*(iva/100))
print(calcular_precio(10))

def crear_usuario(nombre="",email="",activo=True):
    resultado =[]
    if(activo):
        resultado.append((nombre,email))
        return resultado
    else :
        return resultado

listaActivos = []
listaActivos.append(crear_usuario(nombre="uno",email="@gma"))
listaActivos.append(crear_usuario(nombre="dos",email="@gma"))
listaActivos.append(crear_usuario(nombre="tres",email="@gma",activo=False))
listaActivos.append(crear_usuario(nombre="cuatro",email="@gma"))
listaActivos.append(crear_usuario(nombre="cinco",email="@gma",activo=False))
print(listaActivos)

def tabla_multiplicar(numero,hasta=10):
    resultado = []
    for i in range(1,hasta+1):
        resultado.append(numero*i)
    return resultado

print(tabla_multiplicar(1))