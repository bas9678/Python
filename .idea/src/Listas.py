def ordenarTres(n):
    return n%2
def ordenar2(n):
    return n+10
def esDivisible(n):
    return n % 2 != 0
lista = [2,34,53,3,4,2,0,34,1,342,5,6]
lista.sort(key=ordenarTres)
print(lista)
lista.sort(key=ordenar2)
print(lista)
print("------------")
lista.sort(key=esDivisible)
print(lista)

alumno1 = ["a1",3.0,16]
alumno2 = ["a2",9.5,15]
alumno3 = ["a3",5.6,16]
listaAlumno = [alumno1,alumno2,alumno3]
def obtenerNota2(n):
    for e in n:
        if isinstance(e,float):
            return e

listaAlumno.sort(key=obtenerNota2)
print(listaAlumno)






def obtenerNota(n):
    return isinstance(n,int)
lista2=[]
for e in alumno1:
    if obtenerNota(e)== True:
        lista2.append(e)
for e in alumno2:
    if obtenerNota(e)==True:
        lista2.append(e)
for e in alumno3:
    if obtenerNota(e)==True:
        lista2.append(e)
lista2.sort()
