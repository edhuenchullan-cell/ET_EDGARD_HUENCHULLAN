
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

def unidades_categoria(categoria, diccionario1, diccionario2):
    total = 0
    for clave, caracteristicas in diccionario1.items():
        if categoria.upper() == caracteristicas[1].upper():
            total += diccionario2[clave][1]
    print(f"Se encontraron {total} prendas para la categoria {categoria}")

def busqueda_precio(p_min, p_max, diccionario1, diccionario2):
    lista_temporal = []
    for clave, caracteristicas in diccionario2.items():
        if (caracteristicas[0] >= p_min and caracteristicas[0] <= p_max) and caracteristicas[1] > 0:
            lista_temporal.append(f"{diccionario1[clave][0]}--{clave}")
    if len(lista_temporal) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print(f"Las prendas encontradas son: {lista_temporal}")

def buscar_codigo(codigo, diccionario2):
    for clave, caracteristicas in diccionario2.items():
        if codigo.upper() == clave.upper():
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, diccionario2):
    codigo = codigo.upper()
    existe = buscar_codigo(codigo, diccionario2)
    if not existe:
        return False
    else:
        diccionario2[codigo][0] = int(nuevo_precio)
        return True

def valida_codigo(codigo, diccionario1):
    existe = buscar_codigo(codigo, diccionario1)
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

def valida_color(color):
    if len(color.strip()) == 0:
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
    
def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, diccionario1, diccionario2):
    existe = buscar_codigo(codigo, diccionario2)
    if existe:
        return False
    else:
        diccionario1[codigo.upper()] = [nombre, categoria, talla, color, material, es_unisex]
        diccionario2[codigo.upper()] = [int(precio), int(unidades)]
        return True
    
def eliminar_prenda(codigo, diccionario1, diccionario2):
    codigo = codigo.upper()
    existe = buscar_codigo(codigo, diccionario1)
    if not existe:
        return False
    else:
        del diccionario1[codigo]
        del diccionario2[codigo]
        return True

def main():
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
    while True:
        op = leer_opcion()
        if op == 1:
            categoria = input("Ingrese una categoría: ")
            unidades_categoria(categoria, prendas, bodega)
        elif op == 2:
            while True:
                try:
                    p_min = int(input("Ingrese el precio mínimo: "))
                    if p_min < 0:
                        print("Valor debe ser mayor o igual a 0")
                        continue
                    else:
                        p_max = int(input("Ingrese el precio máximo: "))
                        if p_max < 0:
                            print("Valor debe ser mayor o igual a 0")
                            continue
                        elif p_max < p_min:
                            print("El precio máximo no puede ser menor al precio mínimo")
                        else:
                            break
                except ValueError:
                    print("Valor ingresado no es válido")
                    continue
            print()
            busqueda_precio(p_min, p_max, prendas, bodega)
        elif op == 3:
            while True:
                codigo_inp = input("Ingrese el código de la prenda: ")
                precio_inp = input("Ingrese el nuevo precio: ")
                precio_ok = valida_precio(precio_inp)
                if not precio_ok:
                    print("Precio ingresado no es válido")
                else:
                    actualizado = actualizar_precio(codigo_inp, precio_inp, bodega)
                    if not actualizado:
                        print("El código no existe")
                    elif actualizado:
                        print("Precio actualizado")
                while True:
                    continuar = input("¿Desea actualizar otro precio (s/n)?: ")
                    if continuar != "s" and continuar != "n":
                        print("Opción ingresada no es válida")
                        continue
                    else:
                        break
                if continuar == "s":
                    continue
                else:
                    break
        elif op == 4:
            print()
            codigo_inp = input("Ingrese el código: ")
            codigo_valido = valida_codigo(codigo_inp, bodega)
            if codigo_valido == -1:
                print("Código ingresado ya existe")
            elif not codigo_valido:
                print("Código ingresado no es válido")
            else:
                nombre_inp = input("Ingrese el nombre de la prenda: ")
                if not valida_nombre(nombre_inp):
                    print("Nombre ingresado no es válido")
                else:
                    categoria_inp = input("Ingrese la categoría: ")
                    if not valida_categoria(categoria_inp):
                        print("Categoría ingresada no es válida")
                    else:
                        talla_inp = input("Ingrese la talla: ")
                        if not valida_talla(talla_inp):
                            print("Talla ingresada no es válida")
                        else:
                            color_inp = input("Ingrese el color: ")
                            if not valida_color(color_inp):
                                print("Color ingresado no es válido")
                            else:
                                material_inp = input("Ingrese el material: ")
                                if not valida_material(material_inp):
                                    print("Material ingresado no es válido")
                                else:
                                    es_unisex = input("¿Es unisex (s/n)?: ")
                                    es_unisex_valido = valida_unisex(es_unisex)
                                    if es_unisex_valido == -1:
                                        print("Valor ingresado no es válido")
                                    else:
                                        if es_unisex == "s":
                                            es_unisex == True
                                        else:
                                            es_unisex == False                                  
                                        precio_inp = input("Ingrese el precio:")
                                        if not valida_precio(precio_inp):
                                            print("Precio ingresado no es válido")
                                        else:
                                            unidades_inp = input("Ingrese el número de unidades: ")
                                            if not valida_unidades(unidades_inp):
                                                print("Cantidad ingresada no es válida")
                                            else:
                                                se_agrego = agregar_prenda(codigo_inp, nombre_inp, categoria_inp, talla_inp, color_inp, material_inp, es_unisex, precio_inp, unidades_inp, prendas, bodega)
                                                if se_agrego:
                                                    print("Prenda agregada")
                                                else:
                                                    print("El código ya existe")
        elif op == 5:
            codigo_inp = input("Ingrese el código: ")
            se_elimino = eliminar_prenda(codigo_inp, prendas, bodega)
            if se_elimino:
                print("Prenda eliminada")
            else:
                print("El código no existe")
        elif op == 6:
            print("Programa finalizado.")
            return
        else:
            print("Debe seleccionar una opción válida")
            continue

main()
                


