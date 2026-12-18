#AlejandraMontefinale_001D_A


def menu():
    print("=======MENÚ PRINCIPAL=======")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta ")
    print("4. Agregar herramienta ")
    print("5. Eliminar herramienta ")
    print("6. Salir ")

def validar_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción dentro del menú: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opción válida ")
        except ValueError:
            print("Debe seleccionar una opción válida ")

def validar_texto(texto):
    return len(texto.strip()) > 0

def validar_num (n_precio):
    try:
        precio = int (n_precio)
        return 0>= precio 
    except ValueError:
        print("El precio minimo debe ser mayor o igual a cero")
        return False
    

def unidades_categoria(herramientas, bodega, categoria):
    try:
        nombre = input("Ingrese nombre de herramienta a buscar: ").upper()
        for i in categoria:
            if i == nombre:
                return True
    except ValueError:
        print("Ingrese un nombre valido")

def busqueda_precio (herramientas, bodega, p_min, p_max):
    print("El precio minimo debe ser mayor o igual a cero, y menor o igual al precio máximo")

def buscar_codigo(codigo, diccionario):
    codigo_ver = codigo
    for i in diccionario: 
        if i == codigo_ver:
            return True
    return False

def actualizar_precio():
    print("actualizar")

def eliminar_herramienta(herramientas,bodega, codigo):
    print("función de eliminar ")


def main():
    herramientas = {
        'H001' : ['Taladro Percutor','electrica','taladro','Bosh','Alemania', True],
        'H002' : ['Martillo Carpintero', 'manual', 'martillo', 'Stanley' 'USA', False],
        'H003' : ['Sierra Circular','electrica','sierra', 'DeVWalt','USA', True],
        'H004' : ['Nivel Laser','medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005' : ['Juego Llaves','manual','llave','Tramontina', 'Brasil', False],
        'H006' : ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita','Japon', True]
    }
    bodega = {
        'H001' : [89990, 8],
        'H002' : [12990, 15],
        'H003' : [149990, 3],
        'H004' : [199990, 0],
        'H005' : [34990, 6],
        'H006' : [79990, 4]
    }
    opcion = 0
    while opcion != 6:
        menu()
        opcion = validar_opcion()
        if opcion == 1:
            print("1")
        elif opcion == 2:
            print("2")

        elif opcion == 3:
            respuesta = 0
            
            while respuesta != "n":
                codigo = input("Ingrese codigo de precio que desea actualizar: ")
                if buscar_codigo(codigo ,herramientas) == False:
                    print("El código no existe ")
                else:
                    while True:
                        n_precio = int(input("Ingrese nuevo precio a cambiar: "))
                        if validar_num (n_precio):
                            break
                        print("Precio actualizado ")
                    
                respuesta = input("¿Desea actualizar otro precio (s/n)?: ")
        
        elif opcion == 4:
            print("4")
        elif opcion == 5:
            codigo = input("Ingrese codigo de herramienta a eliminar: ")
            if buscar_codigo(codigo ,herramientas) == False:
                print("El código no existe ")
            elif buscar_codigo(codigo ,herramientas) == True:
                print("Herramienta eliminada")

        elif opcion == 6:
            print("Programa finalizado")


main()