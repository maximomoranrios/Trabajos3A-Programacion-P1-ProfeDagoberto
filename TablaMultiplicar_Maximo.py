'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Sin funciones

'''

numero = int(input("Ingresa el numero de la tabla que deseas imprimir: "))

print(f"Tabla del {numero}")

print(f"{numero} x 1 = {numero*1}")
print(f"{numero} x 2 = {numero*2}")
print(f"{numero} x 3 = {numero*3}")
print(f"{numero} x 4 = {numero*4}")
print(f"{numero} x 5 = {numero*5}")
print(f"{numero} x 6 = {numero*6}")
print(f"{numero} x 7 = {numero*7}")
print(f"{numero} x 8 = {numero*8}")
print(f"{numero} x 9 = {numero*9}")
print(f"{numero} x 10 = {numero*10}")


'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Con estructuras de control
  2.- Sin funciones

'''

tabla_num = int(input("Ingresa el numero de la tabla que deseas imprimir: "))

for contador in range(1, 11):
    print(f"{tabla_num} x {contador} = {tabla_num*contador}")


'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Con estructuras de control con While
  2.- Sin funciones

'''

valor_tabla = int(input("Ingresa el numero de la tabla que deseas imprimir: "))

contador = 1

while contador <= 10:
    print(f"{valor_tabla} x {contador} = {valor_tabla*contador}")
    contador += 1


'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Con funciones

'''

# Funcion para imprimir la tabla
def imprimir_tabla(tabla, multiplicador):

    resultado = tabla * multiplicador

    print(f"{tabla} x {multiplicador} = {resultado}")

    return resultado


# Pedir el numero de la tabla
numero_tabla = int(input("Ingresa el numero de la tabla que deseas imprimir: "))


# Invocar la funcion manualmente
imprimir_tabla(numero_tabla, 1)
imprimir_tabla(numero_tabla, 2)
imprimir_tabla(numero_tabla, 3)
imprimir_tabla(numero_tabla, 4)
imprimir_tabla(numero_tabla, 5)
imprimir_tabla(numero_tabla, 6)
imprimir_tabla(numero_tabla, 7)
imprimir_tabla(numero_tabla, 8)
imprimir_tabla(numero_tabla, 9)
imprimir_tabla(numero_tabla, 10)