import os

paquetes = {
    "TW001": ["Caribe Express", "relax", 7, True, False, "Santiago"],
    "TW002": ["Aventura Patagonia", "aventura", 10, False, True, "Puerto Montt"],
    "TW003": ["Europa Cultural", "cultural", 15, True, True, "Santiago"],
    "TW004": ["Altiplano Trek", "aventura", 8, False, True, "Arica"],
    "TW005": ["Playa Relax", "relax", 5, True, False, "La Serena"],
    "TW006": ["Santiago Histórico", "cultural", 3, False, True, "Santiago"],
}



oferta = {
    "TW001": [850000, 20],
    "TW002": [620000, 12],
    "TW003": [2990000, 0],
    "TW004": [480000, 8],
    "TW005": [390000, 15],
    "TW006": [180000, 25],
}


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
            
def buscar_codigo(codigo, oferta):
    codigo_buscado = codigo.upper()
    for clave in oferta:
        if clave.upper() == codigo_buscado:
            return True
    return False

def cupos_tipo(tipo, paquetes, oferta):
    tipo_buscado = tipo.lower()
    total_cupos = 0
    for codigo, datos in paquetes.items():
        if datos[1].lower() == tipo_buscado:
            for clave_oferta, datos_oferta in oferta.items():
                if clave_oferta.upper() == codigo.upper():
                    total_cupos += datos_oferta[1]
    print(f"El total de cupos disponibles es: {total_cupos}")
def busqueda_precio(p_min, p_max, paquetes, oferta):
    encontrados = []
    for codigo, datos_oferta in oferta.items():
        precio = datos_oferta[0]
        cupos = datos_oferta[1]
        if p_min <= precio <= p_max and cupos != 0:
            for clave_paquete, datos_paquete in paquetes.items():
                if clave_paquete.upper() == codigo.upper():
                    encontrados.append(f"{datos_paquete[0]}--{clave_paquete}")
    if not encontrados:
        print("No hay paquetes en ese rango de precios.")
    else:
        encontrados.sort(key=lambda item: item.split("--")[0])
        print(f"Los paquetes encontrados son: {encontrados}")
def actualizar_precio(codigo, nuevo_precio, oferta):
    if not buscar_codigo(codigo, oferta):
        return False
    for clave in oferta:
        if clave.upper() == codigo.upper():
            oferta[clave][0] = nuevo_precio
            return True
    return False
def validar_codigo(codigo):
    return codigo(codigo, str) and codigo.strip() != ""
def validar_nombre(nombre):
    return nombre(nombre, str) and nombre.strip() != ""
def validar_tipo(tipo):
    return tipo in ("aventura", "relax", "cultural")
def validar_duracion_dias(duracion):
    return duracion(duracion, int) and duracion > 0
def validar_incluye_vuelo(valor):
    return valor in ("s", "n")
def validar_incluye_guia(valor):
    return valor in ("s", "n")
def validar_ciudad_base(ciudad):
    return ciudad(ciudad, str) and ciudad.strip() != ""
def validar_precio(precio):
    return precio(precio, int) and precio > 0
def validar_cupos(cupos):
    return cupos(cupos, int) and cupos >= 0
def agregar_paquete(codigo, nombre, tipo, duracion_dias, incluye_vuelo, incluye_guia, ciudad_base, precio, cupos, paquetes, oferta):
    if buscar_codigo(codigo, paquetes) or buscar_codigo(codigo, oferta):
        return False
    paquetes[codigo] = [nombre, tipo, duracion_dias, incluye_vuelo, incluye_guia, ciudad_base]
    oferta[codigo] = [precio, cupos]
    return True
def eliminar_paquete(codigo, paquetes, oferta):
    if not buscar_codigo(codigo, oferta):
        return False
    for clave in list(oferta.keys()):
        if clave.upper() == codigo.upper():
            del oferta[clave]
    for clave in list(paquetes.keys()):
        if clave.upper() == codigo.upper():
            del paquetes[clave]
    return True

while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de paquete")
    print("2. Búsqueda de paquetes por rango de precio")
    print("3. Actualizar precio de paquete")
    print("4. Agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")
    print("=====================================")
    opcion = leer_opcion()
    os.system("cls")
    if opcion == 1:
        tipo = input("Ingrese tipo de paquete a consultar: ")
        cupos_tipo(tipo, paquetes, oferta)
    elif opcion == 2:
        while True:
            try:
                precio_min = int(input("Ingrese precio mínimo: "))
                precio_max = int(input("Ingrese precio máximo: "))
                if precio_min < 0 or precio_max < 0 or precio_min > precio_max:
                    print("Debe ingresar valores enteros")
                    continue
                busqueda_precio(precio_min, precio_max, paquetes, oferta)
                break
            except ValueError:
                print("Debe ingresar valores enteros")
                
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código del paquete: ")
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
            except ValueError:
                print("El precio debe ser un número entero positivo")
                repetir = input("¿Desea actualizar otro precio (s/n)?: ")
                if repetir == "n":
                    break
                continue
            if not validar_precio(nuevo_precio):
                print("El precio debe ser un número entero positivo")
            else:
                if actualizar_precio(oferta, codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
            repetir = input("¿Desea actualizar otro precio (s/n)?: ")
            if repetir == "n":
                break
            
    elif opcion == 4:
        codigo = input("Ingrese código del paquete: ")
        nombre = input("Ingrese nombre del paquete: ")
        tipo = input("Ingrese tipo (aventura/relax/cultural): ")
        duracion_dias = input("Ingrese duración (días): ")
        vuelo_str = input("¿Incluye vuelo? (s/n): ")
        guia_str = input("¿Incluye guía turístico? (s/n): ")
        ciudad_base = input("Ingrese ciudad base: ")
        paquete_precio = input("Ingrese precio: ")
        paquete_cupos = input("Ingrese cupos: ")
        try:
            duracion_dias = int(duracion_dias)
        except ValueError:
            duracion_dias = -1
        try:
            precio = int(paquete_precio)
        except ValueError:
            precio = -1
        try:
            cupos = int(paquete_cupos)
        except ValueError:
            cupos = -1
        if (
            validar_codigo(codigo)
            and validar_nombre(nombre)
            and validar_tipo(tipo)
            and validar_duracion_dias(duracion_dias)
            and validar_incluye_vuelo(vuelo_str)
            and validar_incluye_guia(guia_str)
            and validar_ciudad_base(ciudad_base)
            and validar_precio(precio)
            and validar_cupos(cupos)
        ):
            incluye_vuelo = vuelo_str == "s"
            incluye_guia = guia_str == "s"
            if agregar_paquete(codigo, nombre, tipo, duracion_dias, incluye_vuelo, incluye_guia, ciudad_base, precio, cupos, paquetes, oferta):
                print("Paquete agregado")
            else:
                print("El código ya existe")
        else:
            print("Datos inválidos")
    elif opcion == 5:
        codigo = input("Ingrese código del paquete a eliminar: ")
        if eliminar_paquete(codigo, paquetes, oferta):
            print("Paquete eliminado")
        else:
            print("El código no existe")
    elif opcion == 6:
        print("Programa finalizado.")
        break
    #lol