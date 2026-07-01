import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def leer_csv_generico(nombre_archivo:str, funcion_criterio:any) -> list:

    lista_generica = []

    if os.path.exists(nombre_archivo):
        with open(nombre_archivo, 'r', encoding = "utf-8") as archivo:
            archivo.readline() 
            for linea in archivo: 
                linea = reemplazar_caracteres(linea, "\n", "") 
                lista = separar_cadena(linea, ",")
                diccionario = funcion_criterio(lista)
                lista_generica.append(diccionario)

    return lista_generica

def reemplazar_caracteres(cadena_original:str, caracter_viejo:str, caracter_nuevo:str) -> str:
    if type(cadena_original) == str and type(caracter_viejo) == str and type(caracter_nuevo) == str:
        cadena_nueva = ""

        for i in range(len(cadena_original)):
            if cadena_original[i] == caracter_viejo:
                cadena_nueva += caracter_nuevo
            else:
                cadena_nueva += cadena_original[i]

        return cadena_nueva
    else:
        return ""
    
def separar_cadena(cadena:str, separador:str) -> list:
    lista_separada = []
    if type(cadena) == str and type(separador) == str:
        palabra_actual = ""

        for i in range(len(cadena)):
            if cadena[i] == separador:
                lista_separada.append(palabra_actual)
                palabra_actual = "" 
            else:
                palabra_actual += cadena[i]

    lista_separada.append(palabra_actual)        

    return lista_separada

def guardar_csv_generica(nombre_archivo:str, cabecera:str, dato:list, funcion_criterio:any) -> bool:
    retorno = False

    if type(dato) == list and len(dato) > 0:
        retorno = True
        with open(nombre_archivo, "w", encoding = "utf-8") as archivo:
            archivo.write(cabecera + "\n")

            for i in range(len(dato)):
                dato_csv = funcion_criterio(dato[i])
                if i != len(dato) - 1:
                    archivo.write(dato_csv + "\n")
                else:
                    archivo.write(dato_csv)

    return retorno

def es_digito(cadena:str):
    """Verifica si el dato ingresado es un digito valido (que no sea letra, '0' o numero negativo)

    Args:
        cadena (_type_): dato a verificar

    Returns:
        _type_: true o false
    """
    if len(cadena) == 0:
        return False
    
    for caracter in cadena:
        if not (caracter >= '0' and caracter <= '9'):
            return False
    return True

# def es_entero(cadena:str) ->bool:
#     for caracter in cadena:
#         if not (caracter >= '0' and caracter <= '9'):
#             return False
#     return True


def Verificar_Datos_cargados(Dato:list):
    retorno = False
    if (len(Dato)> 0):
        retorno = True
    else:
        print("Usted no ingreso los datos requeridos para que" \
                    " este programa funcione,porfavor ingrese los datos necesarios")
        return retorno

def cargar_vector_numeros(vector:list,cantidad_elementos:int):
    """carga en un vector los datos(numeros) ingresados por el usuario

    Args:
        vector (list): donde se guardan los numeros ingresados
        cantidad_elementos (int): cuantas veces quiere que el usuario ingrese numeros
    """
    for i in range(cantidad_elementos):
        numero = (input(f"ingrese las notas del {i+1}º alumno(trimestre1): "))
        while not es_digito(numero) or (int(numero) == 0 or int(numero) < 0 or int(numero) >10):
            print ('Error. Reingrese un numero: ')
            numero = (input(f"ingrese las notas del {i + 1}º alumno(trimestre1): "))

        numero2 = (input(f"ingrese las notas del {i+1}º alumno(trimestre2): "))
        while not es_digito(numero2) or (int(numero2) == 0 or int(numero2) < 0 or int(numero2) >10):
            print ('Error. Reingrese un numero: ')
            numero2 = (input(f"ingrese las notas del {i + 1}º alumno(trimestre2): "))

        numero3 = (input(f"ingrese las notas del {i+1}º alumno(trimestre3): "))
        while not es_digito(numero3) or (int(numero3) == 0 or int(numero3) < 0 or int(numero3) >10):
            print ('Error. Reingrese un numero: ')
            numero3 = (input(f"ingrese las notas del {i + 1}º alumno(trimestre3): "))
  
        vector.append((int(numero), int(numero2), int(numero3)))

# def Transformar_a_minuscula(Dato:any):
    # MAYUS = "A"
    # MINUS = "a"
    # Dato_copia = ""
    # for caracter in range(len(Dato)):
    #     if caracter == MAYUS:
    #         Dato_copia += MINUS
    #         return Dato_copia

# def crear_diccionario_notas_trimestre(lista:list) -> dict:
    
#     diccionario = {}
    
#     if type(lista) == list:
#         diccionario = {
#             "1°trimestre" : lista[0],
#             "2°trimestre" : lista[1],
#             "3°trimestre" : lista[2],
#         }

#     return diccionario

# def mostrar_lista_diccionario(notas_trimestre:list) -> bool:
#     if type(notas_trimestre) == list and len(notas_trimestre) > 0:
#         retorno = True
#         for i in range(len(notas_trimestre)):
#             mostrar_diccionario(notas_trimestre[i])
#             print("")
#     else:
#         retorno = False
    
#     return retorno
                
# def mostrar_diccionario(diccionario:dict) -> bool:
#     if type(diccionario) == dict and len(diccionario) > 0:
#         retorno = True
#         for clave in diccionario:
#             print(f"{clave} : {diccionario[clave]}")
#     else:
#         retorno = False
    
#     return retorno

def guardar_csv_generica(nombre_archivo:str, cabecera:str, dato:list, funcion_criterio:any) -> bool:
    retorno = False

    if type(dato) == list and len(dato) > 0:
        retorno = True
        with open(nombre_archivo, "w", encoding = "utf-8") as archivo:
            #1. Guardar los encabezados de las columnas en la primera línea:
            archivo.write(cabecera + "\n")

            for i in range(len(dato)):
                #Crear una línea con todos los datos para cada elemento de la lista.
                dato_csv = funcion_criterio(dato[i])
                #Ahora sólo nos falta guardarlo dentro del archivo:
                if i != len(dato) - 1:
                    archivo.write(dato_csv + "\n")
                else:
                    archivo.write(dato_csv)

def crear_dato_csv(diccionario:dict) -> str:
    lista_claves = list(diccionario.values())
    linea = unir_cadena(lista_claves, ",")

    return linea

def unir_cadena(lista:list, separador:str = ",") -> str:
    cadena_nueva = ""

    for i in range(len(lista)):
        if i == len(lista) - 1:
            cadena_nueva += f"{str(lista[i])}"
        else:
            cadena_nueva += f"{str(lista[i])}{separador}"

    return cadena_nueva

def normalizar_fila_entero(lista:list) -> list:
    fila = []
    if type(lista) == list and len(lista) > 0:
        for i in range(0, len(lista)):  
            fila.append(int(lista[i]))
    return fila

def guardar_csv_matriz(nombre_archivo:str, cabecera:str, matriz:list) -> bool:
    retorno = False
    
    if type(matriz) == list and len(matriz) > 0:
        retorno = True
        with open(nombre_archivo, "w", encoding = "utf-8") as archivo:
            archivo.write(cabecera + "\n")

            for fila in range(len(matriz)):
                linea = unir_cadena(matriz[fila],",")

                if fila != len(matriz) - 1:
                    archivo.write(linea + "\n")
                else:
                    archivo.write(linea)

    return retorno

def mostrar_matriz(matriz:list) -> None:
    matriz_leida = []
    for fil in range(len(matriz)):
        for col in range(obtener_cantidad_columnas(matriz)):
            matriz_leida.append(matriz[fil][col])
    
    return matriz_leida
        

def obtener_cantidad_columnas(matriz:list) -> int:
    cantidad_columnas = 0
    if type(matriz) == list and len(matriz) > 0:
        cantidad_columnas = len(matriz[0])
 
    return cantidad_columnas

def leer_csv_matriz(nombre_archivo:str) -> list:
    matriz = []

    if os.path.exists(nombre_archivo):
        with open(nombre_archivo, 'r', encoding = "utf-8") as archivo:
            archivo.readline()
            for linea in archivo:
                linea = reemplazar_caracteres(linea, "\n", "")
                fila_valores = separar_cadena(linea, ",")

                fila_valores2 = normalizar_fila_entero(fila_valores)
                matriz.append(fila_valores2)
    
    return matriz

# def buscar_por_nota_menor(Matriz:list,minimo_nota:int):
#     nota_menor = []
#     Matriz_leida = mostrar_matriz(Matriz)
#     for i in range(len(Matriz_leida)):
#         if Matriz_leida[i] < minimo_nota:
#             nota_menor.append(Matriz_leida)
#             break
#     print(f"Alumnos: {nota_menor}")
#     return nota_menor

# def lista_str_a_int (matriz:list):
#     for i in range(len(matriz)):
#         matriz[i] = int(matriz[i])
#     return matriz

def buscar_por_nota_menor(matriz:list,minimo_nota:int):
    desaprobados = []
    
    for fila in matriz:
        for elemento in fila:
            numero = int(elemento)
            if numero < minimo_nota:
                desaprobados.append(fila)
                break
    
    return desaprobados

def mostrar_desaprobados(matriz:list, minimo_nota:int) -> bool:
    desaprobados = buscar_por_nota_menor(matriz, minimo_nota)
    
    if len(desaprobados) > 0:
        print(f"--- Alumnos desaprobados (nota menor a {minimo_nota}) ---")
        for fila in desaprobados:
            print(fila)
        return True
    else:
        print("No hay alumnos desaprobados.")
        return False
    
def calcular_porcentaje_aprobados(matriz:list) -> tuple:
    """calcula el porcentaje de alumnos aprobados y desaprobados

    Args:
        matriz (list): matriz con las notas de los alumnos

    Returns:
        tuple: (porcentaje_aprobados, porcentaje_desaprobados)
    """
    total_alumnos = len(matriz)
    
    if total_alumnos == 0:
        return (0, 0)
    
    desaprobados = buscar_por_nota_menor(matriz, 7)
    cantidad_desaprobados = len(desaprobados)
    cantidad_aprobados = total_alumnos - cantidad_desaprobados
    
    porcentaje_aprobados = (cantidad_aprobados * 100) / total_alumnos
    porcentaje_desaprobados = (cantidad_desaprobados * 100) / total_alumnos
    
    return (porcentaje_aprobados, porcentaje_desaprobados)


def mostrar_porcentaje_aprobados(matriz:list) -> bool:
    """muestra por pantalla el porcentaje de aprobados y desaprobados

    Args:
        matriz (list): matriz con las notas de los alumnos

    Returns:
        bool: True si pudo calcular y mostrar, False si la matriz está vacía
    """
    if len(matriz) == 0:
        print("No hay datos cargados para calcular porcentajes.")
        return False
    
    porcentajes = calcular_porcentaje_aprobados(matriz)
    porcentaje_aprobados = porcentajes[0]
    porcentaje_desaprobados = porcentajes[1]
    
    print(f"Porcentaje de aprobados: {porcentaje_aprobados:.2f}%")
    print(f"Porcentaje de desaprobados: {porcentaje_desaprobados:.2f}%")
    
    return True

def calcular_promedio_columna(matriz:list, columna:int) -> float:
    """calcula el promedio de una columna (trimestre) de la matriz

    Args:
        matriz (list): matriz con las notas de los alumnos
        columna (int): indice de la columna a promediar (0,1,2)

    Returns:
        float: promedio de esa columna
    """
    acumulador = 0
    cantidad_filas = len(matriz)
    
    for fila in matriz:
        acumulador += fila[columna]
    
    if cantidad_filas == 0:
        return 0
    
    promedio = acumulador / cantidad_filas
    return promedio


def calcular_promedios_trimestres(matriz:list) -> list:
    """calcula el promedio de los 3 trimestres

    Args:
        matriz (list): matriz con las notas de los alumnos

    Returns:
        list: lista con los 3 promedios [promedio_t1, promedio_t2, promedio_t3]
    """
    promedios = []
    cantidad_columnas = obtener_cantidad_columnas(matriz)
    
    for columna in range(cantidad_columnas):
        promedio_columna = calcular_promedio_columna(matriz, columna)
        promedios.append(promedio_columna)
    
    return promedios


def buscar_mejor_trimestre(promedios:list) -> list:
    """busca cual/cuales trimestres tienen el promedio mas alto (contempla empates)

    Args:
        promedios (list): lista con los promedios de cada trimestre

    Returns:
        list: lista con los indices (numero de trimestre) que tienen el promedio mas alto
    """
    mejor_promedio = promedios[0]
    
    for i in range(len(promedios)):
        if promedios[i] > mejor_promedio:
            mejor_promedio = promedios[i]
    
    mejores_trimestres = []
    for i in range(len(promedios)):
        if promedios[i] == mejor_promedio:
            mejores_trimestres.append(i + 1)
    
    return mejores_trimestres


def mostrar_mejor_trimestre(matriz:list) -> bool:
    """muestra por pantalla cual fue el trimestre con mejor promedio

    Args:
        matriz (list): matriz con las notas de los alumnos

    Returns:
        bool: True si pudo calcular, False si la matriz esta vacia
    """
    if len(matriz) == 0:
        print("No hay datos cargados para calcular el mejor trimestre.")
        return False
    
    promedios = calcular_promedios_trimestres(matriz)
    mejores = buscar_mejor_trimestre(promedios)
    
    print("--- Promedios por trimestre ---")
    for i in range(len(promedios)):
        print(f"Trimestre {i + 1}: {promedios[i]:.2f}")
    
    if len(mejores) == 1:
        print(f"El trimestre con mejor promedio fue el {mejores[0]}")
    else:
        cadena_trimestres = unir_cadena(mejores, ", ")
        print(f"Hay un empate entre los trimestres: {cadena_trimestres}")
    
    return True