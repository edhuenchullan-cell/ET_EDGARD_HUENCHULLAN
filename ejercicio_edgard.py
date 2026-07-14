prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
 
}

bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2]
}

def leer_opcion():
    print()
    print('''
========== MENÚ PRINCIPAL ==========
1. Unidades por categoría
2. Búsqueda de prendas por rango de precio
3. Actualizar precio de prenda
4. Agregar prenda
5. Eliminar prenda
6. Salir
=====================================
''')
    try:
        opcion = int(input("Ingrese una opción: "))
        if opcion < 1 or opcion > 6:
            return False
        else:
            return opcion
    except ValueError:
        return False

def unidades_categoria(categoria):
    total = 0
    for clave, caracteristicas in prendas.items():
        if categoria.upper() == caracteristicas[1].upper():
            total += bodega[clave][1]
    print(f"Se encontraron {total} prendas para la categoria {categoria}")

def busqueda_precio(p_min, p_max):
    lista_temporal = []
    for clave, caracteristicas in bodega.items():
        if (caracteristicas[0] >= p_min and caracteristicas[0] <= p_max) and caracteristicas[1] > 0:
            lista_temporal.append(f"{prendas[clave][0]}--{clave}")
    if len(lista_temporal) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print(f"Las prendas encontradas son: {lista_temporal}")

def buscar_codigo(codigo):
    for clave, caracteristicas in bodega.items():
        if codigo.upper() == clave.upper():
            return True
    return False

def actualizar_precio(codigo, nuevo_precio):
    existe = buscar_codigo(codigo)
    if not existe:
        return False
    else:
        bodega[codigo][0] = nuevo_precio

def valida_codigo(codigo):
    existe = buscar_codigo(codigo)
    if existe:
        return -1
    else:
        if len(codigo.strip()) == 0:
            return False
        else:
            return True

def valida_nombre(nombre):
    if len(nombre.strip()) == 0:
        return False
    return True

def valida_categoria(categoria):
    if len(categoria.strip()) == 0:
        return False
    return True

def valida_talla(talla):
    if len(talla.strip()) == 0:
        return False
    return True

def valida_material(material):
    if len(material.strip()) == 0:
        return False
    return True

def valida_unisex(unisex):
    if unisex != "s" and unisex != "n":
        return -1
    elif unisex == "s":
        return True
    else:
        return False
    
def valida_precio(precio):
    try:
        precio = int(precio)
        if precio > 0:
            return True
        else:
            return False
    except ValueError:
        return False
    
def valida_unidades(unidades):
    try:
        unidades = int(unidades)
        if unidades >= 0:
            return True
        else:
            return False
    except ValueError:
        return False