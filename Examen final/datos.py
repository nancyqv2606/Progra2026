import pandas as pd

#Aquí vamos a cargar los datos
def preparar_datos():

    try:
        #en esta parte se lee el archivo de ventas
        datos = pd.read_csv("Descargar RELESSA_detalle_ventas.csv")

        #Voy a limpar el codigo, en esta etapa. 
        #Vamos a quitar el simbolo de colones
        datos["Total"] = datos["Total"].str.replace("₡", "")

        #Vamos a quitar los puntos de los miles
        datos["Total"] = datos["Total"].str.replace(".", "", regex=False)

        #Aqui vamos a cambiar las comas por puntos
        datos["Total"] = datos["Total"].str.replace(",", ".", regex=False)

        #esta parte me costó pero vamos a convertir los precios a numeros
        datos["Total"] = pd.to_numeric(datos["Total"])

        print("Archivo cargado correctamente")

        return datos

    except FileNotFoundError:
        print("No se encontro el archivo")
        return None

    except ValueError:
        print("Hay un problema con los numeros")
        return None

    #En esta etapa vamos a llamar a la funcion para cargar los datos
datos = preparar_datos()

#Aqui vemos si los datos si se cargaron correctamente
if __name__ == "__main__":
    datos = preparar_datos()

    if datos is not None:
        print(datos.head(50))
        print("\nPERIODOS REGISTRADOS:")
        print(datos["Periodo"].unique())