
def leer_opcion():
    op = 0
    while op < 1 or op >6:
        try:
            op = int(input("Ingrese una opcion numerica (Del 1 al 6): "))
        except ValueError:
            opc=0
    return op

def copias_genero(genero):
    buscargenero = input("Ingrese el género literario que desea buscar: ").strip().lower()
    contadorgenero = 0
    for i in range (len(DiccionarioLibros["genero"])):
        if DiccionarioLibros["genero"]["i"] == buscargenero:
            for i in rangre (len(DiccionarioLibros["codigolibro"])):
                if DiccionarioLibros["codigolibro"][i] == DiccionarioPrestamo["codigolibro"][i]:
                    contadorgenero += 1
        else:
            print("Genero no encontrado.")
        print(f"El total de libros con el genero buscado son: {contadorgenero}")

        
def busqueda_multa(multa_min, multa_max):
    multa_min =0
    multa_max =0
    while multa_min < 1:
        try:
            multa_min = int(input("Ingrese el valor de la multa minima: "))
        except ValueError:
            multa_min =0
            
    while multa_max < 1:
        try:
            multa_max = int(input("Ingrese el valor de la multa maxima: "))
        except ValueError:
            multa_max =0
            
    for i in range (len(DiccionarioPrestamo["precio_multa"])):
        if DiccionarioPrestamo["precio_multa"][i] >= multa_min and DiccionarioPrestamo["precio_multa"][i] <= multa_max:
            if DiccionarioPrestamo["copias_disponibles"][i] != 0:
                print(f"{DiccionarioPrestamo[i]}")
        else:
            print("No hay libros en ese rango de multa.")

def buscar_codigo(codigo):
    for i in range (len(DiccionarioPrestamo["codigolibro"])):
        if DiccionarioPrestamo["codigolibro"][i] == codigo:
            return True 
        else:
            return False
def pos_codigo(cod):
    pos = -1
    for i in range (len(DiccionarioPrestamo["codigolibro"])):
        if DiccionarioPrestamo["codigolibro"][i] == cod:
            pos = i
            break
        return pos

def actualizar_multa(codigo, nueva_multa):
    codigo = input("Ingrese el codigo del libro: ")
    pos = pos_codigo(codigo)
    if buscar_codigo(codigo) == True:
        nueva_multa = int(input("Ingrese la nueva multa del libro: "))
        DiccionarioPrestamo["precio_multa"].pop(pos)
        DiccionarioPrestamo["precio_multa"][pos].append(nueva_multa)
    else:
         print("El codigo ingresado no se encuentra registrado.")
         deseaactualizar = input("Desea actualizar otra multa ? (s/n): ").strip().lower()
         
         while deseaactualizar == "s":
             codigo = input("Ingrese el codigo del libro: ")
    pos = buscar_codigo(codigo)
    if buscar_codigo(codigo) == True:
        nueva_multa = int(input("Ingrese la nueva multa del libro: "))
        DiccionarioPrestamo["precio_multa"].pop(pos)
        DiccionarioPrestamo["precio_multa"][pos].append(nueva_multa)
    else:
        print("El codigo ingresado no se encuentra registrado.")
        deseaactualizar = input("Desea actualizar otra multa ? (s/n): ").strip().lower()

def valida_codigo(codigo):
    if (len(codigo))> 0:
        return True
    else:
        return False
def valida_titulo(titulo):
    if (len(titulo))> 0:
        return True
    else:
        return False

def valida_autor(autor):
    if (len(autor))> 0:
        return True
    else:
        return False
    
def valida_genero(genero):
    if (len(autor))> 0:
        return True
    else:
        return False
def valida_editorial(editorial):
    if (len(editorial))> 0:
        return True
    else:
        return False

def valida_año(año):
    if año > 0:
        return True
    else:
        return False
    
def valida_es_novedad(es_novedad):
    if es_novedad == "s":
        return True
    else:
        return False
def valida_precio_multa(precio_multa):
    if precio_multa > 0:
        return True
    else:
        return False
def valida_copias_disponibles(copias_disponibles):
    if copias_disponibles > 0:
        return True
    else:
        return False


def agregar_libro(codigo, titulo, autor, genero, año, editorial, es_novedad, precio_multa, copias_disponibles):
    codigo=""
    while valida_codigo(codigo)== False:
        codigo = input("ingrese el codigo del libro: ").strip().lower()
    if valida_codigo(codigo)== True:
        titulo = ""
        while valida_titulo(titulo)== False:
            titulo = input("ingrese el titulo del libro: ").strip().lower()
        autor = ""
        while valida_autor(autor)== False:
            autor = input("ingrese el autor del libro: ").strip().lower()
        genero = ""
        while valida_genero(genero)== False:
            genero = input("ingrese el genero del libro: ").strip().lower()
        año = 0
        while valida_año(año)== False:
            año = int(input("ingrese el año del libro: "))
        editorial = ""
        while valida_editorial(editorial)== False:
            editorial = input("ingrese la editorial del libro: ").strip().lower()
        es_novedad = ""
        while valida_es_novedad(es_novedad)== False:
            es_novedad= input("ingrese si el libro es novedad (s/n): ").strip().lower()
        precio_multa = 0
        while valida_precio_multa(precio_multa)== False:
            precio_multa = int(input("ingrese el valor de la multa: "))
        copias_disponibles = 0
        while valida_copias_disponibles(copias_disponibles)== False:
            copias_disponibles = int(input("ingrese el numero de copias disponibles: "))
        print("Libro agregado.")
        DiccionarioLibros["codigolibro"].append(codigo)
        DiccionarioLibros["titulo"].append(titulo)
        DiccionarioLibros["autor"].append(autor)
        DiccionarioLibros["genero"].append(genero)
        DiccionarioLibros["año"].append(año)
        DiccionarioLibros["editorial"].append(editorial)
        DiccionarioLibros["es_novedad"].append(es_novedad)
        DiccionarioPrestamo["codigolibro"].append(codigo)
        DiccionarioPrestamo["precio_multa"].append(precio_multa)
        DiccionarioPrestamo["copias_disponibles"].append(copias_disponibles)
    else:
        print("El codigo ya existe.")
    
    
def eliminar_libro(codigo):
    codigo = input("Ingrese el codigo del libro que desea eliminar: ")
    pos = pos_codigo(codigo)
    if pos < 0:
        print("El código no existe.")
    else:
        DiccionarioLibros["codigolibro"].pop(pos)
        DiccionarioLibros["titulo"].pop(pos)
        DiccionarioLibros["autor"].pop(pos)
        DiccionarioLibros["genero"].pop(pos)
        DiccionarioLibros["año"].pop(pos)
        DiccionarioLibros["editorial"].pop(pos)
        DiccionarioLibros["es_novedad"].pop(pos)
        DiccionarioPrestamo["codigolibro"].pop(pos)
        DiccionarioPrestamo["precio_multa"].pop(pos)
        DiccionarioPrestamo["copias_disponibles"].pop(pos)
        print("Libro eliminado")

codigo=""
titulo = ""
autor = ""
genero = ""
año = 0
editorial = ""
es_novedad = ""
precio_multa = 0
copias_disponibles = 0

DiccionarioLibros = {"codigolibro":[], "titulo":[], "autor":[], "genero":[], "año":[], "editorial":[], "es_novedad":[]}
DiccionarioPrestamo = {"codigolibro":[], "precio_multa":[], "copias_disponibles":[]}
while True:
    print("============MENÚ PRINCIPAL============")
    print("1. Copias por género")
    print("2. Búsqueda de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    opcion = leer_opcion()

    if opcion == 1:
        copias_genero(genero)

    elif opcion == 2:
        busqueda_multa(multa_min, multa_max)

    elif opcion ==3:
        actualizar_multa(codigo, nueva_multa)

    elif opcion == 4:
        agregar_libro(codigo, titulo, autor, genero, año, editorial, es_novedad, precio_multa, copias_disponibles)
        

    elif opcion == 5:
        eliminar_libro(codigo)
        

    elif opcion  ==6:
        print("Programa finalizado")
        break
        
    

