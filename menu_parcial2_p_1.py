from Funciones_parcial2_p_1 import *
from Funciones_parcial2_p_1 import Verificar_Datos_cargados as VDC
from datetime import *
# from Funciones_parcial2_p_1 import crear_diccionario_notas_trimestre as CDNT
# VDC = Verificar_Datos_cargados
# TAM = Transformar_a_minuscula
# CDNT = crear_diccionario_notas_trimestre

def mostrar_menu ():
        """muestra el menu
        """
        print("-----MENU NOTAS (Matematicas)-----")
        print("1.Cargar notas")
        print("1a.Carga desde el archivo csv")
        print("2.Mostrar alumnos desaprobados")
        print("3.alumnos con aplazos")
        print("4.porcentaje de aprobados y desaprobados")
        print("5.trimestre con mejor promedio")
        print("6.Salir Guardando notas cargadas")
        print("6a.Salir sin guardar")

def ejecutar_menu_principal (true):
    """EJECUTA EL MENU PRINCIPAL CON LAS OPCIONES A ELEGIR

        Args:
            true (_type_):true indica si el menu se ejecuta o no
        """
    
    Dia = []
    Dia.append(datetime.today())
    Notas = []
    while true:

        mostrar_menu()

        opcion = input("Ingresa una opción: ")
        
        match opcion:
            
            case "1":
                cargar_vector_numeros(Notas,7)
            case "1a":
                notas_trimestre = leer_csv_matriz("notas.csv")
                for fila in notas_trimestre:
                    Notas.append(fila)
                # guardar_csv_generica("guardado_generico.csv","trimestre1,trimestre2,trimestre3",notas_trimestre,unir_cadena)
            case "2":
                VDC(Notas)
                mostrar_desaprobados(Notas,7)
            case "3":
                VDC(Notas)
                mostrar_desaprobados(Notas,4)
            case "4":
                VDC(Notas)
                mostrar_porcentaje_aprobados(Notas)
            case "5":
                VDC(Notas)
                mostrar_mejor_trimestre(Notas)
            case "6":
                VDC(Notas)
                guardar_csv_matriz(f"{Dia}.csv","trimestre1,trimestre2,trimestre3",Notas)
                break
            case "6a":
                print("Saliendo...")
                break
            case _:
                print("!!!!!!!!!!!!!!!!!!!")
                print("!!OPCIÓN INVALIDA!!")
                print("!!!!!!!!!!!!!!!!!!!")
                print("!!!!!!!!!!!!!!!!!!!")
                print("!!OPCIÓN INVALIDA!!")
                print("!!!!!!!!!!!!!!!!!!!")