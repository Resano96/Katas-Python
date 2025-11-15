#1. Escribe una función que reciba una cadena de texto como parámetro y
#devuelva un diccionario con las frecuencias de cada letra en la cadena.
#Los espacios no deben ser considerados.
from datetime import time
from dbm.sqlite3 import error
from functools import reduce

from UsuarioBanco import UsuarioBanco, transferir_dinero
from arbol import arbol


def ejercicio1(cadena_de_texto):
    listado_letras = {}

    for letra in cadena_de_texto:
        if letra == " ":
            pass
        else:
            if not letra.upper() in listado_letras:
                listado_letras[letra.upper()]= 1
            else:
                listado_letras[letra.upper()] +=1
    return listado_letras

#2. Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map().

def ejercicio2 (lista_numeros):

    return list(map(lambda numero: numero*2,lista_numeros))

#3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros.
# La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

def ejercicio3 (lista_palabras,palabra_a_buscar):
    contador= 0

    for palabra in lista_palabras:
        if palabra.lower() == palabra_a_buscar.lower():
            contador+=1
    return contador

#4. Genera una función que calcule la diferencia entre los valores de dos listas.
# Usa la función map().

def ejercicio4(lista1, lista2):
    return list(map(lambda x, y: x-y, lista1,lista2))

#5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5).
# La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado.
# Si es así, el estado será "aprobado"; de lo contrario, "suspenso".
# La función debe devolver una tupla que contenga la media y el estado.

def ejercicio5(lista_notas, nota_aprobado):
    nota_media = sum(lista_notas)/len(lista_notas)
    estado = "suspendido"

    if nota_media >= nota_aprobado:
        estado = "aprobado"
    tupla = (nota_media,estado)
    return tupla

#6. Escribe una función que calcule el factorial de un número de manera recursiva.

def ejercicio6(numero):
    resultado = 1

    for numerin in range (1,numero+1):
        resultado*=numerin
    return resultado

#7. Genera una función que convierta una lista de tuplas a una lista de strings.
# Usa la función map().

def ejercicio7(lista_de_tuplas):
    lista_de_strings = []

    list(map(lambda tupla: list(map(lambda elemento_tupla: lista_de_strings.append(str(elemento_tupla)),tupla)),lista_de_tuplas))
    lista_de_strings= list(map(str,[elem for tupla in lista_de_tuplas for elem in tupla]))

    #for tupla in lista_de_tuplas:
    #   for elemento_tupla in tupla:
    #        lista_de_strings.append(str(elemento_tupla))

    return lista_de_strings

#8. Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero,
# maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.

def ejercicio8(numero1, numero2):
    try:
        float(numero1)
        float(numero2)
        resultado = numero1/numero2
        return resultado
    except ValueError:
        return "uno de los valores no es numero"
    except ZeroDivisionError:
        return "el segundo numero es 0"

#9. Escribe una función que tome una lista de nombres de mascotas como parámetro y
# devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España.
# La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"].
# Usa la función filter().

def ejercicio9(lista_de_mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    lista_de_mascotas_filtrada = list(filter(lambda mascota: mascota not in prohibidas,lista_de_mascotas))
    return lista_de_mascotas_filtrada

#10. Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

def ejercicio10(lista_de_numeros):
    try:
        promedio = reduce(lambda acumulado,x: acumulado+x,lista_de_numeros)/len(lista_de_numeros)
        return promedio

    except TypeError:
        return "lista vacia"

#11. Escribe un programa que pida al usuario que introduzca su edad.
# Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.

def ejercicio11(edad):
    class EdadFueraDeRango(Exception):
        pass
    try:
        edad = int(edad)
        if edad>120 or 0>edad:
            raise EdadFueraDeRango

        return "ah, que viejo eres, yo tengo menos de 1 mes"

    except ValueError:
        return "esa respuesta no es un numero entero"
    except EdadFueraDeRango:
        return "no te pases de listo, edades en rango porfa"

#12. Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra.
# Usa la función map().

def ejercicio12(frase):
    array_frase = frase.split()

    return list(map(lambda palabra: len(palabra),array_frase))

#13. Genera una función que, para un conjunto de caracteres,
# devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas.
# Las letras no pueden estar repetidas. Usa la función map().

def ejercicio13(conjunto_de_caracteres):
    tupla =[]

    list(map(lambda caract: tupla.append((caract.upper(),caract.lower())), conjunto_de_caracteres))
    tupla_sin_repetidas = set(tupla)

    return tupla_sin_repetidas

#14. Crea una función que retorne las palabras de una lista que comiencen con una letra en específico.
# Usa la función filter().

def ejercicio14(lista_de_palabras, letra):

    lista_de_palabras= list(filter(lambda palabra: palabra[0].upper()==letra.upper(),lista_de_palabras))
    return lista_de_palabras

#15. Crea una función lambda que sume 3 a cada número de una lista dada.

def ejercicio15(lista_numeros):
    return list(map(lambda numero: numero+3,lista_numeros))

#16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y
# devuelva una lista de todas las palabras que sean más largas que n.
# Usa la función filter().

def ejercicio16(lista_palabras,numero):
    lista_palabras_larga = list(filter(lambda palabra: len(palabra)>numero,lista_palabras))
    return lista_palabras_larga

#17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente.
# Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().

def ejercicio17(lista_de_numeros):
    numero_total = reduce(lambda acumulado,numero: int(str(acumulado)+str(numero)),lista_de_numeros)
    return numero_total

#18. Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes
# (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.

def ejercicio18(nombre,edad,nota,nota_de_corte):
    estudiantes=[]

    for i in range(len(nombre)):
        estudiante ={}
        estudiante["nombre"]= nombre[i]
        estudiante["edad"] = edad[i]
        estudiante["nota"] = nota[i]
        estudiantes.append(estudiante)

    estudiantes_aprobados = list(filter(lambda estudiante: estudiante["nota"]>=nota_de_corte,estudiantes))
    return [estudiantes, estudiantes_aprobados]

#19. Crea una función lambda que filtre los números impares de una lista dada.

def ejercicio19(lista_numeros):
    return list(filter(lambda x: x%2==1,lista_numeros))


#20. Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int.
# Usa la función filter().

def ejercicio20(lista_int_str):

    return list(filter(lambda x: type(x)== int, lista_int_str))

#21. Crea una función que calcule el cubo de un número dado mediante una función lambda.

def ejercicio21(numero):

    return (lambda n: n**3)(numero)

#22. Dada una lista numérica, obtén el producto total de los valores.
# Usa la función reduce()

def ejercicio22(lista_numeros):
    return reduce(lambda acumulado, numero: acumulado*numero,lista_numeros)

#23. Concatena una lista de palabras.
# Usa la función reduce().

def ejercicio23(lista_de_palabras):
    return reduce(lambda acumulado, palabra: acumulado+palabra,lista_de_palabras)

#24. Calcula la diferencia total en los valores de una lista.
# Usa la función reduce().

def ejercicio24(lista_numeros):
    return reduce(lambda diferencia_total, valor: diferencia_total-valor, lista_numeros)

#25. Crea una función que cuente el número de caracteres en una cadena de texto dada.

def ejercicio25(string):
    return len(string)

#26. Crea una función lambda que calcule el resto de la división entre dos números dados.

def ejercicio26(numero1,numero2):
    return (lambda n1,n2:n1%n2)(numero1,numero2)

#27. Crea una función que calcule el promedio de una lista de números.

def ejercicio27(lista_numeros):
    return reduce(lambda acumulado,x: acumulado+x,lista_numeros)/len(lista_numeros)

#28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.

def ejercicio28(lista):
    vistos = set()
    return next((elemento for elemento in lista if elemento in vistos or vistos.add(elemento)), "no se repiten")

#29. Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.

def ejercicio29(dato):
    lista_caracteres =list(dato)
    for i in range(len(lista_caracteres)-4):
        lista_caracteres[i]= "*"

    return reduce(lambda acumulado, caracter: str(acumulado)+str(caracter),lista_caracteres)

#30. Crea una función que determine si dos palabras son anagramas, es decir,
# si están formadas por las mismas letras pero en diferente orden.

def ejercicio30(palabra1,palabra2):
    return "es anagrama" if sorted(palabra1.lower()) == sorted(palabra2.lower()) else "no es anagrama"

#31. Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista.
# Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.

def ejercicio31(lista_nombres, nombre):
    try:
        lista_nombres.index(nombre)
        return "si esta"
    except ValueError:
        return "no esta"

#32. Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre en la lista y devuelva el puesto del empleado si se encuentra;
# de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.

def ejercicio32(lista_empleados, empleado):

    empleado_a_buscar= empleado.split(" ")

    return next(
        (emp["puesto"] for emp in filter(
            lambda e: all([
                 e["nombre"]== empleado_a_buscar[0],
                 e["apellido1"]==empleado_a_buscar[1],
                 e["apellido2"] == empleado_a_buscar[2]
            ]),
            lista_empleados
        )),
        "nadie tiene ese nombre"
    )

#33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.

def ejercicio33(lista1,lista2):

    return reduce(
        lambda acumulado, valor: acumulado+valor,
                  [
                      reduce(lambda acumulado,valor: acumulado+valor,lista1),
                      reduce(lambda acumulado,valor: acumulado+valor,lista2)
                  ])



'''
34. 1. Crea la clase Arbol

- Define un árbol genérico con un tronco y ramas como atributos.
- Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
- Código a seguir:

    1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
    2. Implementar el méto do crecer_tronco para aumentar la longitud del tronco en una unidad.
    3. Implementar el méto do nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
    4. Implementar el méto do crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
    5. Implementar el méto do quitar_rama para eliminar una rama en una posición específica.
    6. Implementar el méto do info_arbol para devolver información sobre la longitud del tronco, 
    el número de ramas y sus longitudes.

 Caso de uso:
 a. Crear un árbol.
 b. Hacer crecer el tronco una unidad.
 c. Añadir una nueva rama.
 d. Hacer crecer todas las ramas una unidad.
 e. Añadir dos nuevas ramas.
 f. Retirar la rama situada en la posición 2
 g. Obtener información sobre el árbol.
'''
def ejercicio34(ancho_arbol_base,crecimiento_arbol,ramas_nuevas, crecimiento_ramas, ramas_cortar):
    arbol1 = arbol(ancho_arbol_base)
    print(arbol1.info_arbol())

    arbol1.crecerArbol(crecimiento_arbol)
    print(arbol1.info_arbol())

    for i in range(ramas_nuevas):
        arbol1.nuevaRama()
    print(arbol1.info_arbol())

    arbol1.crecerRamas(crecimiento_ramas)
    print(arbol1.info_arbol())

    arbol1.quitarRama(ramas_cortar)
    print(arbol1.info_arbol())

def ejercicio35(usuario1, dinero_u1, usuario2, dinero_u2, ingreso, din_transferencia, retirada):
    u1 = UsuarioBanco(usuario1,dinero_u1)
    u2 = UsuarioBanco(usuario2,dinero_u2)
    print(u2.agregar_dinero(ingreso))
    print(transferir_dinero(u2, u1, din_transferencia))
    print(u1.retirar_dinero(retirada))
    print(f"{u1.nombre} ahora tiene {u1.saldo}")
    print(f"{u2.nombre} ahora tiene {u2.saldo}")

def ejercicio36(texto,opcion,palabra="",palabra_nueva=""):
    #pal = input("Sobre que palabra actuamos?")
    procesar_texto(texto, opcion,palabra,palabra_nueva)


def procesar_texto(texto, opcion, pal="", pal_nueva=""):
    array_palabras = texto.split(" ")
    if opcion == "contar":
        print(contar(array_palabras))
    elif opcion == "reemplazar":
        print(reemplazar(array_palabras, pal,pal_nueva))
    elif opcion == "eliminar":
        print(eliminar(array_palabras, pal))

def contar(array_texto):
    diccionario = {}

    for p in array_texto:
        p = p.lower()
        if not p in diccionario.keys():
            diccionario[p] = 1
        else:
            diccionario[p] += 1
    return diccionario

def reemplazar(array_texto, pal,pal_nueva):

    for i in range(len(array_texto)):
        if array_texto[i] == pal:
            array_texto[i] = pal_nueva
    nuevo_texto = " ".join(array_texto)
    return nuevo_texto

def eliminar(texto, pal):
    texto_filtrado = filter(lambda palabra: palabra != pal, texto)
    nuevo_texto = " ".join(texto_filtrado)
    return nuevo_texto

def ejercicio37(hora):
    array_hora= hora.split(",")
    try:
        hora = time(int(array_hora[0]),int(array_hora[1]))
    except ValueError:
        return "hora no valida"
    momento = ""
    if time(8,00)<=hora<time(13,00):
        momento = "mañana"

    elif time(13,00)<=hora<time(21,00):
        momento = "tarde"
    elif time(21,00)<=hora<time(8,00):
        momento = "noche"

    return f"son las {hora}, por tanto es {momento}"

def ejercicio38(nota):
    texto =""
    try:

        if 0<nota<69:
            texto = "insuficiente"
        elif nota<79:
            texto = "bien"
        elif nota<89:
            texto = "muy bien"
        elif nota<100:
            texto = "excelente"
    except TypeError:
        return "formato de dato no valido"
    return texto

def ejercicio39(forma, tupla):
    lista_formas =["rectangulo", "triangulo", "circulo"]
    if forma in lista_formas:
        area = 0
        pi = 3.14
        if forma == lista_formas[0]:
            area = tupla[0]*tupla[1]
        elif forma == lista_formas[1]:
            area = (tupla[0]*tupla[1])/2
        elif forma == lista_formas[2]:
            area = pi*tupla[0]*2

        return area
    else:
        return "forma no valida"
def ejercicio40(precio):
    cupon= input("Tienes cupon? (s/n)")
    if cupon.lower() == "s":
        try:
            valor_cupon = int(input("Dime el valor del cupon"))
            if precio > valor_cupon > 0:
                precio_final = precio-valor_cupon
                return f"el precio final es: {precio_final}"
        except ValueError:
            return "Solo valen codigos numericos"
        return "cupon no valido"
    return precio

