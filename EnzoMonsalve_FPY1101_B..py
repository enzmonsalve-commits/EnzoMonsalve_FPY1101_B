def codigo(codigo):
    if len(codigo.strip().upper()) >0 :
        return True
    else:
        return False

def titulo(titulo):
    if len(titulo.strip().upper()) >0:
        return True
    else:
        return False
    
def artista(artista):
    if len(artista.strip().upper()) > 0:
        return True
    else:
        return False
    
def genero(genero):
    if len(genero.strip().upper()) > 0:
        return True
    else:
        return False

def anio_lanzamiento(anio_lanzamiento):
    if  0 > anio_lanzamiento:
        return True
    else:
        return False
    
def sello_discografico(sello_discografico):
    if len(sello_discografico.strip().upper()) > 0:
        return True
    else:
        return False
    
def precio(precio):
    if 0 >= precio:
        return True
    else:
        False
def copias(copias):
    if 0 >= copias:
        return True
    else:
        False

def es_nacional(es_nacional):
    if es_nacional == "S":
        return True
    elif es_nacional == "N":
        return False

def buscar_codigo(codigo,diccionario):
    codigo_norm=codigo.upper().strip()
    for clave in diccionario:
        clave.upper() == codigo_norm
        return True
    return False

def buscar_codigo_real(codigo, albumes):
    codigo_norm = codigo.upper().strip()
    for clave in albumes:
        clave.upper() == codigo_norm
        return clave
    return None


def agregar_album(albumes,catalogos,titulo,codigo,artista, genero, anio, sello, nacional, copias, precio,diccionario):
    if buscar_codigo(codigo,diccionario):
        return False
    codigo_limpio=int(input)
    albumes[codigo_limpio]=[titulo.strip(),artista,genero,anio,sello,nacional]
    catalogos[codigo_limpio]=[precio,copias]
    return True

def eliminar_album(codigo,albumes,catalogo):
    if buscar_codigo(codigo,albumes):
        codigo_real= buscar_codigo_real(codigo,albumes,catalogo)
        albumes[codigo_real]
        catalogo[codigo_real]
        return True
    return False

def mostar_menu():
    print("=====MENU PRINCIPAL=====")
    print("1. Copias de genero")
    print("2. Busqueda de albumes por rango de precio")
    print("3. Actualizar precio de album ")
    print("4. Agregar album ")
    print("5. Eliminar album")
    print("6. Salir")
    print("="*25)

def leer_opcion():
    try:
        while True:
            opcion=int(input("Ingrese una opcion: "))
            if 1<= opcion <= 6:
                return opcion
            print("Se debe ingresar una opcion valida")
            break
    except ValueError:
        print("Se debe ingresar una opcion valida.")



def main():
    albumes = {
        "AL001" : ["tierra y mar", "los porteños", "rock", 2018, "sonidoSur", True],
        "AL002" : ["noche eterna ","dark room ","metal ", 2020, "nightlabel", False],
        "AL003" : ["Pop hits 2022", "varios", "pop", 2022, "GlobalBeats", True],
        "AL004" : ["Alma latina", "C. reyes", "salsa", 2019, "RitmoVivo", True],
        "AL005" : ["Jazz en casa", "The blue  trio ", "jazz", 2021, "BlueNote",False],
        "Al006" : ["Electronica 5.0", "DJ Phantom ", "elecntronica",2023 ,"WaveSound",False]
    }
    catalogo ={
        "Al001" : [9990, 8],
        "AL002" : [11990, 0],
        "AL003" : [7990, 15],
        "AL004" : [9990, 4],
        "AL005" : [13990, 2],
        "AL006" : [8990, 7]
    }
    opcion = 0
    while opcion !=6:
        mostar_menu()
        opcion=leer_opcion()
        if opcion == 1:
            copias=input("Ingrese genero a consultar: ")
        elif opcion== 2:
            try:
                while True:
                    precio_min=float(input("Ingrese precio minimo: "))
                    precio_max=float(input("Ingrese pecio maximo: "))
                    if precio_min < 1 or precio_min > precio_max:
                        print("El minimo debe ser mayor o igual a cero y menor o igual al precio maximo")
                    else:
                        break
            except ValueError:
                print("Debe ingresar valores enteros")
        elif opcion == 3:
            while True:
                codigo=input("Ingrese el codigo del album: ")
                precio=int(input("Ingrese el nuevo precio que desea actualizar: "))
                #if actualizar_precio(precio):
                    #nuevo_precio(codigo,nuevo_precio,albumes)
                    #print("Precio actualizado")
                #else:                                                     No supe como hacer la funcion de actualizar :)
                    #print("El precio nuevo debe ser valido")
                    #break
        elif opcion == 4:
                codigo=int(input("Inrese el codigo del album: "))
                titulo=input("Ingrese el titulo de la cancion: ")
                artista=input("Ingrese el nombre del artista: ")
                genero=input("Ingrese el genero de la cancion: ")
                anio=int(input("Ingrese el año de lanzamiento de la cancion: "))
                sello=input("Ingrese el sello discografico: ")
                nacional=input("Es nacional? (s/n): ")
                precio=float(input("Ingrese el precio: "))
                copias=int(input("Ingrese las copias : "))

                if not codigo(codigo):
                    print("Se debe ingresar un codigo valido")
                if not titulo(titulo):
                    print("Se debe ingresar un titulo valido")
                if not artista(artista):
                    print("Se debe ingresar el nombre de un artista valido")
                if not genero(genero):
                    print("Se debe ingresar un genero valido")
                if not anio_lanzamiento(anio):
                    print("Se debe ingresar un año valido")
                if not sello_discografico(sello):
                    print("Se debe ingresar un sello valido")
                if not es_nacional(nacional):
                    print("Solo debe ingresar S/N ")
                if not precio(precio):
                    print("Se debe ingresar un precio valido")
                if not copias(copias):
                    print("Se debe ingresar cantidad de copias validas")
                
        elif opcion == 5:
                codigo=input("Ingrese el codigo que desea eliminar: ")
                if eliminar_album(codigo,albumes,catalogo):
                    print("Album eliminado correctamente.")
                else:
                    print("El album no se ha encontrado.")
        elif opcion == 6:
                print("Programa finalizado")
main() 