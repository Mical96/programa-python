"""
•	Nombre del estudiante: Elis Chacón
•	Grupo: 481
•	Programa: Ingeniería de Telecomunicaciones
•	Código Fuente: autoría propia
"""

productos = []
numero_minimo_productos = 5

def obtener_input_valido(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("Entrada no válida. Por favor ingrese un número entero.")

def obtener_codigo_unico():
    codigo = obtener_input_valido("Código: ")
    codigo_valido = False 
    while not codigo_valido: 
        for producto in productos: 
            if producto["codigo"] == codigo: 
                print("El código ya existe. Por favor ingrese un código único.")
                codigo = obtener_input_valido("Código: ")
                break
        else: 
            codigo_valido = True
    return codigo

def obtener_stock_minimo(codigo):
    if codigo in range(1,6):
        return 7
    else:
        return 5

def validar_nueva_adicion():
    if len(productos) >= numero_minimo_productos:
        respuesta = input("¿Desea ingresar otro producto? (s/n): ")
        if respuesta.lower() != 's':
            return False
    return True
    
seguir_ingresando = True
while seguir_ingresando:
    print(f"Ingrese los datos para el producto {len(productos)+1}:")
    codigo = obtener_codigo_unico()
    nombre = input("Nombre: ")
    stock_actual = obtener_input_valido("Stock actual: ")
    stock_minimo = obtener_stock_minimo(codigo)
    productos.append({ "codigo": codigo, "nombre": nombre, "stock_actual": stock_actual, "stock_minimo": stock_minimo })
    seguir_ingresando = validar_nueva_adicion()

def auditoria(productos):
    for producto in productos:
        if producto["stock_actual"] < producto["stock_minimo"]:
            producto["stock_para_reponer"] = producto["stock_minimo"] - producto["stock_actual"]
        else:
            producto["stock_para_reponer"] = 0

def imprimir_auditoria(productos):
    for producto in productos:
        if producto["stock_para_reponer"] > 0:
            print(f"El producto {producto['nombre']} (Código: {producto['codigo']}) tiene un stock actual de {producto['stock_actual']} y necesita reabastecer {producto['stock_para_reponer']} unidades.")

auditoria(productos)
imprimir_auditoria(productos)
