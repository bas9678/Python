# main.py
import EjerciciosFunciones as libreria # Importamos la clase del otro archivo

# --- EJERCICIO 1 ---
libreria.saludar()
libreria.saludar("Juan", "Buenas tardes")

# --- EJERCICIO 2 ---
precio_final = libreria.calcular_precio(100, iva=21)
print(f"Precio con IVA: {precio_final}")

# --- EJERCICIO 3 ---
lista_activos = []
lista_activos.append(libreria.crear_usuario("uno", "uno@com"))
lista_activos.append(libreria.crear_usuario("dos", "dos@com", False))
lista_activos.append(libreria.crear_usuario("tres", "tres@com"))
lista_activos.append(libreria.crear_usuario("cuatro", "cuatro@com", False))

print("\nLista de usuarios:")
for usuario in lista_activos:
    print(usuario)
