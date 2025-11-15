from katas import ejercicio1, ejercicio2, ejercicio3, ejercicio4, ejercicio5, ejercicio6, ejercicio7, ejercicio8, \
    ejercicio9, ejercicio10, ejercicio11, ejercicio12, ejercicio13, ejercicio14, ejercicio15, ejercicio16, ejercicio17, \
    ejercicio18, ejercicio19, ejercicio20, ejercicio21, ejercicio22, ejercicio23, ejercicio24, ejercicio25, ejercicio26, \
    ejercicio27, ejercicio28, ejercicio29, ejercicio30, ejercicio31, ejercicio32, ejercicio33, ejercicio34, ejercicio35, \
    ejercicio36, ejercicio37, ejercicio38, ejercicio39, ejercicio40

frase_de_ejemplo = "Hola que tal"
print("Ejercicio1: Contar letras de una frase ")
print(f"La frase es: {frase_de_ejemplo}")
print(f"El resultado es: {ejercicio1(frase_de_ejemplo)}\n")

lista_numeros_ejemplo = [1, 2, 3, 4, 5, 6]
print("Ejercicio2: Doble de la lista con map")
print(f"La lista es: {lista_numeros_ejemplo}")
print(f"El resultado es: {ejercicio2(lista_numeros_ejemplo)}\n")

lista_palabras_ejemplo = ["palabra","frase","texto", "Palabra"]
palabra_a_buscar = "palabra"
print("Ejercicio3: Contar veces que esta una palabra")
print(f"La lista es: {lista_palabras_ejemplo}")
print(f"El resultado es: {ejercicio3(lista_palabras_ejemplo,palabra_a_buscar)}\n")

lista_numeros_ejemplo1 = [6,5,4,3,2,1]
print("Ejercicio4: Restar 2 listas")
print(f"La lista es: {lista_numeros_ejemplo} y {lista_numeros_ejemplo1}")
print(f"El resultado es: {ejercicio4(lista_numeros_ejemplo, lista_numeros_ejemplo1)}\n")

lista_notas= [6,7,9,4,2,6,8,4,1,6,8,9]
nota_aprobado = 3
print("Ejercicio5: Lista de notas y devolver una tupla con la media y el estado")
print(f"La las notas son: {lista_notas} y la nota de aprobado es: {nota_aprobado}")
print(f"El resultado es: {ejercicio5(lista_notas,nota_aprobado)}\n")

numero_factorial = 10
print("Ejercicio6: Factorial de un numero")
print(f"El numero factorial es: {numero_factorial}")
print(f"El resultado es: {ejercicio6(numero_factorial)}\n")

lista_de_tuplas = [("hola","adios"), (10,20), (True,False), ([],[])]
print("Ejercicio7: Conversor de lista de tuplas a lista de strings")
print(f"El lista de tuplas: {lista_de_tuplas}")
print(f"El resultado es: {ejercicio7(lista_de_tuplas)}\n")

numero1 = 10
numero2 = 0
print("Ejercicio8: Dividir dos numeros manejando excepciones")
print(f"los numeros son: {numero1} y {numero2}")
print(f"El resultado es: {ejercicio8(numero1,numero2)}\n")

lista_mascotas = ["Perro","Gato","Poco Mas","Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
print("Ejercicio9: Filtrar mascotas con lista")
print(f"La lista de mascotas es:{lista_mascotas} ")
print(f"El resultado es: {ejercicio9(lista_mascotas)}\n")

lista_numeros= [1,2,3,4,5,6,7,8]
print("Ejercicio10: Promedio de lista de numeros con excepcion")
print(f"La lista de numeros es:{lista_numeros} ")
print(f"El resultado es: {ejercicio10(lista_numeros)}\n")

edad= "10"
print("Ejercicio11: Edad comprobando parametros")
#edad= input("Que edad tienes")
print(f"El resultado es: {ejercicio11(edad)}\n")

frase_de_ejemplo = "Hola que tal estas"
print("Ejercicio12: Longitud de palabras usando map()")
print(f"La frase es: {frase_de_ejemplo} ")
print(f"El resultado es: {ejercicio12(frase_de_ejemplo)}\n")

frase_de_ejemplo = "Hola que tal estas"
print("Ejercicio13: Devolver una lista con tuplas por cada caracter")
print(f"La frase es: {frase_de_ejemplo} ")
print(f"El resultado es: {ejercicio13(frase_de_ejemplo)}\n")

lista_palabras_ejemplo = ["palabra","frase","texto", "Palabra"]
letra = "p"
print("Ejercicio14: Filtrar una lista por la primera letra")
print(f"La frase es: {lista_palabras_ejemplo} y la letra {letra}")
print(f"El resultado es: {ejercicio14(lista_palabras_ejemplo,letra)}\n")

lista_numeros= [1,2,3,4,5,6,7,8]
print("Ejercicio15: Sumar 3 a cada elemento de una lista")
print(f"La lista de numeros es: {lista_numeros}")
print(f"El resultado es: {ejercicio15(lista_numeros)}\n")

lista_palabras_ejemplo= ["palabra","frase","texto","Palabra"]
numero1 = 6
print("Ejercicio16: Filtrar las palabras que tengan mas letras que un numero")
print(f"La lista de palabras es: {lista_palabras_ejemplo} y el numero es {numero1}")
print(f"El resultado es: {ejercicio16(lista_palabras_ejemplo,numero1)}\n")

lista_numeros= [1,2,3,4,5,6,7,8]

print("Ejercicio17: Concatenar numeros con reduce")
print(f"La lista de numeros es: {lista_numeros}")
print(f"El resultado es: {ejercicio17(lista_numeros)}\n")

nombre = ["mario", "jose", "fernando", "antonio"]
edad = [23,32,42,25]
nota = [50,70,80,100]
nota_corte = 90
print("Ejercicio18: Crear un diccionario y usar filter()")
print(f"La lista de nombres es: {nombre}, la lista de edades es: {edad}, la lista de notas es: {nota} y la nota de corte es{nota_corte}")
print(f"El diccionario quedaria asi: {ejercicio18(nombre,edad,nota,nota_corte)[0]}")
print(f"El resultado filtrado es: {ejercicio18(nombre,edad,nota,nota_corte)[1]}\n")

lista_numeros= [1,2,3,4,5,6,7,8]
print("Ejercicio19: Buscar los pares")
print(f"La lista de numeros es: {lista_numeros}")
print(f"El resultado es: {ejercicio19(lista_numeros)}\n")

lista_int_str = [1,2,3,4,5,"a","b","c","10"]
print("Ejercicio20: Buscar los numeros de una lista de numeros y texto")
print(f"La lista es: {lista_int_str}")
print(f"El resultado es: {ejercicio20(lista_int_str)}\n")

numero1 = 6
print("Ejercicio21: Cubo de un numero dado")
print(f"El numero es: {numero1}")
print(f"El resultado es: {ejercicio21(numero1)}\n")

lista_numeros= [1,2,3,4,5,6,7,8]
print("Ejercicio22: Producto de lista de numeros")
print(f"La lista de numeros es: {lista_numeros}")
print(f"El resultado es: {ejercicio22(lista_numeros)}\n")

lista_strings=["q","u","e", " ", "g","u","a","y"]
print("Ejercicio23: Concatenar strings")
print(f"La lista de strings es: {lista_strings}")
print(f"El resultado es: {ejercicio23(lista_strings)}\n")

lista_numeros= [1,2,3,4,5,6,7,8]
print("Ejercicio24: Diferencia total")
print(f"La lista de numeros es: {lista_numeros}")
print(f"El resultado es: {ejercicio24(lista_numeros)}\n")

string = "tres"
print("Ejercicio25: Longitud de una string")
print(f"La string es: {string}")
print(f"El resultado es: {ejercicio25(string)}\n")

numero1= 6
numero2= 4
print("Ejercicio26: Calculo del resto con lambda")
print(f"El numero1 es: {numero1} y el numero2 {numero2}")
print(f"El resultado es: {ejercicio26(numero1,numero2)}\n")

lista_numeros= [1,2,3,4,5,6,7,8]
print("Ejercicio27: Promedio, creo que este es lo mismo que el ejercicio10")
print(f"La lista de numeros es: {lista_numeros}")
print(f"El resultado es: {ejercicio27(lista_numeros)}\n")

lista= [1,3,5,6,8,31,5,2,5,1]
print("Ejercicio28: Buscar el primer elemento repetido usando next()")
print(f"La lista es: {lista}")
print(f"El resultado es: {ejercicio28(lista)}\n")

dato = "Rigoberto"
print("Ejercicio29: Enmascarar toda la variable menos los ultimos 4")
print(f"La variable es: {dato}")
print(f"El resultado es: {ejercicio29(dato)}\n")

palabra1 = "Amor"
palabra2 = "Roma"
print("Ejercicio30: Comprueba si son anagramas dos palabras")
print(f"La variable es: {palabra1} y {palabra2}")
print(f"El resultado es: {ejercicio30(palabra1,palabra2)}\n")

lista_strings = ["hola","que","tal", "estas"]
palabra = "hola"
print("Ejercicio31: Comprobar si una palabra esta en una lista")
print(f"La lista es: {lista_strings} y {palabra}")
print(f"El resultado es: {ejercicio31(lista_strings,palabra)}\n")

empleados = [
    {"nombre": "Ana", "apellido1": "García", "apellido2": "López", "dni": "12345678A", "puesto": "Ingeniera"},
    {"nombre": "Luis", "apellido1": "Martínez", "apellido2": "Santos", "dni": "23456789B", "puesto": "Diseñador"},
    {"nombre": "Marta", "apellido1": "Rodríguez", "apellido2": "Fernández", "dni": "34567890C", "puesto": "Administrativa"},
    {"nombre": "Carlos", "apellido1": "Pérez", "apellido2": "Gómez", "dni": "45678901D", "puesto": "Programador"},
    {"nombre": "Laura", "apellido1": "Hernández", "apellido2": "Ruiz", "dni": "56789012E", "puesto": "Directora"},
    {"nombre": "Javier", "apellido1": "Díaz", "apellido2": "Moreno", "dni": "67890123F", "puesto": "Contable"},
]
empleado_a_buscar = "Carlos Pérez Gómez"
print("Ejercicio32: Comprobar que existe un empleado y devolver su puesto")
print(f"La lista es: {empleados}\nEl empleado a buscar es: {empleado_a_buscar}")
print(f"El resultado es: {ejercicio32(empleados,empleado_a_buscar)}\n")

lista_numeros_ejemplo1 = [6,5,4,3,2,1]
lista_numeros_ejemplo = [1,2,3,4,5,6,7,8]
print("Ejercicio33: Usar lambda para sumar los valores de dados")
print(f"La lista1 es: {lista_numeros_ejemplo1} y la lista2 es: {lista_numeros_ejemplo}")
print(f"El resultado es: {ejercicio33(lista_numeros_ejemplo1,lista_numeros_ejemplo)}\n")

longitud_base = 3
crecimiento = 1
ramas_a_añadir = 2
crecimiento_ramas = 3
rama_a_eliminar = 1
print("Ejercicio34: Crea la clase arbol e implementa las funciones \n"
      f"\t Longitud base: {longitud_base}\n"
      f"\t Crecer tronco: {crecimiento}\n"
      f"\t Nueva(s) rama(s): {ramas_a_añadir}\n"
      f"\t Crecer rama(s): {crecimiento_ramas}\n"
      f"\t Quitar rama nº {rama_a_eliminar}")
print(f"El resultado es: \n")
ejercicio34(longitud_base,crecimiento,ramas_a_añadir,crecimiento_ramas,rama_a_eliminar)

usuario1 = "Alicia"
usuario2 = "Bob"
dinero_u1 = 100
dinero_u2 = 50
ingreso = 20
din_transferencia = 80
retirada = 50
print("Ejercicio35: Crear la clase UsuarioBanco e implementar las funciones \n"
      f"\t Crear dos usuarios: {usuario1} con saldo inicial de {dinero_u1} y {usuario2} con saldo inicial de {dinero_u2}, ambos con cuenta corriente\n"
      f"\t Agregar {ingreso} a {usuario2}\n"
      f"\t Transferir {din_transferencia} de {usuario2} a {usuario1}\n"
      f"\t Retirar {retirada} del saldo de {usuario1}")
ejercicio35(usuario1, dinero_u1, usuario2, dinero_u2, ingreso, din_transferencia, retirada)

texto= "El sol brilla y el sol calienta mucho"
palabra = "sol"
nueva_palabra = "luna"

print("Ejercicio36: Crear la funcion llamada porcesar_texto que vale para:\n"
      "Contar palabras\n"
      "Reemplazar palabras\n"
      "Eliminar palabras\n")
print("el texto de ejeplo es:\n"
      f"{texto}\n")
print("Si separamos por palabras, el resultado es:")
ejercicio36(texto, "contar")
print(f"Si reemplazamos la palabra {palabra} por la palabra {nueva_palabra} el resultado es:")
ejercicio36(texto, "reemplazar", palabra, nueva_palabra)
print(f"Si eliminamos la palabra {palabra} el resultado es:")
ejercicio36(texto, "eliminar", palabra)
print()

hora_introducida = "10,20"

print("Ejercicio37: Comprobar hora, puede ser mañana, tarde o noche")
print(f"{ejercicio37(hora_introducida)}\n")

nota = 80
print("Ejercicio38: Escribe un programa que determine la nota en texto segun la calificacion numerica")
print(f"el alumno ha sacado {nota}, corresponde con un {ejercicio38(nota)}\n")

forma = "rectangulo"
tupla = (10,5)

print(f"Ejercicio39: Escribe una funcion que tome los parametros de {forma}, {tupla} y muestre su area")
print(f"El area es de: {ejercicio39(forma, tupla)}\n")


print(f"Ejercicio40: Propgrama que utilice condicionales para determinar el precio final de un producto")
precio = int(input("dime el precio del producto\n"))
print(ejercicio40(precio))

#quitar # linea 61