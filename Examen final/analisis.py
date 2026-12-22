#Esta funcion suma todas las ventas
def total_ventas(datos):

    total = datos["Total"].sum()

    return total


#Esta funcion suma las unidades vendidas
def total_productos(datos):

    cantidad = datos["Cantidad"].sum()

    return cantidad


#Esta funcion cuenta los registros
def contar_ventas(datos):

    cantidad = len(datos)

    return cantidad


#Esta funcion muestra las primeras 10 ventas
def mostrar_ventas(datos):

    print(datos.head(10))


#Esta funcion calcula las ventas por periodo
def ventas_por_campana(datos):

#Quitamos el servicio de flete
#En un momento no consideré que podéa aparecer esto como un producto.
#Ya que se agraga a la factura.
    productos = datos[datos["Código"] != "TRANSPORTE-00"]

    #Sumamos las ventas de cada periodo
    ventas = productos.groupby("Periodo")["Total"].sum()

    return ventas


#Esta parte se ejecutan las pruebas del archivo
if __name__ == "__main__":

#Importamos la funcion que carga los datos
    from datos import preparar_datos

#Cargamos el archivo CSV
    datos = preparar_datos()

#Revisamos que los datos se cargaron
    if datos is not None:

#Mostramos el total de ventas
        print("Total de ventas:", total_ventas(datos))

#Mostramos las unidades vendidas
        print("Unidades vendidas:", total_productos(datos))

#Mostramos la cantidad de registros
        print("Cantidad de registros:", contar_ventas(datos))

#Mostramos las primeras 10 ventas
        mostrar_ventas(datos)

#Mostramos las ventas por periodo sin el flete
        print("\nVENTAS POR PERIODO:")
        print(ventas_por_campana(datos))