#Importamos las funciones de los otros archivos
from datos import preparar_datos

from analisis import total_ventas
from analisis import total_productos
from analisis import contar_ventas
from analisis import mostrar_ventas
from analisis import ventas_por_campana

from graficos import grafico_productos
from graficos import grafico_campanas

import matplotlib.pyplot as plt


#Variables globales
NEGOCIO = "RELESSA"
MONEDA = "Colones"
SALIR = 7
TITULO = "ANALISIS DE VENTAS"


#Esta funcion muestra las opciones del programa
def mostrar_menu():

    print("\n==============================")
    print(TITULO)
    print(NEGOCIO)
    print("==============================")

    print("1. Ver total de ventas")
    print("2. Ver unidades vendidas")
    print("3. Ver cantidad de registros")
    print("4. Mostrar primeras 10 ventas")
    print("5. Ver ventas por periodo")
    print("6. Mostrar graficos")
    print("7. Salir")


#Esta funcion controla el programa
def main():

    #Cargamos los datos del archivo CSV
    datos = preparar_datos()

    #Revisamos que los datos se cargaron
    if datos is None:
        print("No se pudieron cargar los datos")
        return

    opcion = 0

    #El menu se repite hasta elegir salir
    while opcion != SALIR:

        mostrar_menu()

        try:
            # Pedimos una opcion al usuario
            opcion = int(input("\nDigite una opcion: "))

        except ValueError:
            print("Error: debe ingresar un numero")
            input("\nPresione Enter para continuar...")
            continue

        if opcion == 1:

            print("\nTOTAL DE VENTAS")
            print("Ventas en", MONEDA, ":", total_ventas(datos))

        elif opcion == 2:

            print("\nUNIDADES VENDIDAS")
            print(total_productos(datos))

        elif opcion == 3:

            print("\nCANTIDAD DE REGISTROS")
            print(contar_ventas(datos))

        elif opcion == 4:

            print("\nPRIMERAS 10 VENTAS")
            mostrar_ventas(datos)

        elif opcion == 5:

            print("\nVENTAS POR PERIODO SIN FLETE")
            print(ventas_por_campana(datos))

        elif opcion == 6:

            print("\nMOSTRANDO GRAFICOS")

            grafico_productos(datos)
            grafico_campanas(datos)

            plt.show()

        elif opcion == 7:

            print("\nGracias por utilizar el programa de Relessa")

        else:

            print("\nOpcion incorrecta, intente nuevamente")

        #Esta pausa permite leer los resultados
        if opcion != SALIR:
            input("\nPresione Enter para volver al menu...")


#Iniciamos el programa
if __name__ == "__main__":
    main()