import matplotlib.pyplot as plt
from datos import preparar_datos


#Esta funcion muestra los 5 productos mas vendidos
def grafico_productos(datos):

#Quitamos el servicio de flete
#En un momento no consideré que podéa aparecer esto como un producto.
#Ya que se agraga a la factura.
    productos = datos[datos["Código"] != "TRANSPORTE-00"]

#Se suman las cantidades de cada producto
    ventas = productos.groupby("Nombre del producto")["Cantidad"].sum()

#Ordenamos de mayor a menor
    ventas = ventas.sort_values(ascending=False)

#Seleccionamos los primeros 5 productos
    ventas = ventas.head(5)

#Creamos una ventana para el grafico
    plt.figure(figsize=(10, 6))

#Dibujamos las barras
    ventas.plot(kind="bar", color="purple")

#Colocamos el titulo
    plt.title("Los 5 productos mas vendidos de Relessa")

#Colocamos los nombres de los ejes
    plt.xlabel("Productos")
    plt.ylabel("Unidades vendidas")

#Acomodamos los nombres de los productos
    plt.xticks(rotation=45, ha="right")

#Aqui se ajusta el grafico
    plt.tight_layout()

#Y guardamos la imagen
    plt.savefig("productos.png")


#Esta funcion muestra las ventas por periodo
def grafico_campanas(datos):

    #Quitamos el servicio de flete
    productos = datos[datos["Código"] != "TRANSPORTE-00"]

    #Sumamos las ventas de cada periodo
    ventas = productos.groupby("Periodo")["Total"].sum()

    #Ordenamos los periodos
    ventas = ventas.sort_index()

    #Creamos otra ventana para el grafico
    plt.figure(figsize=(10, 6))

    #Dibujamos las barras
    ventas.plot(kind="bar", color="green")

    #Colocamos el titulo
    plt.title("Ventas por periodo de Relessa")

    #Colocamos los nombres de los ejes
    plt.xlabel("Periodos")
    plt.ylabel("Ventas en colones")

    #Acomodamos las fechas
    plt.xticks(rotation=30, ha="right")

    #Ajustamos el grafico
    plt.tight_layout()

    #Guardamos la imagen
    plt.savefig("campanas.png")


#Aqui comienza la prueba principal
if __name__ == "__main__":

    #Cargamos los datos del archivo CSV
    datos = preparar_datos()

    #Revisamos que los datos se cargaron
    if datos is not None:

        #Creamos el grafico de productos
        grafico_productos(datos)

        #Creamos el grafico de ventas por periodo
        grafico_campanas(datos)

        #Mostramos los dos graficos
        plt.show()
    