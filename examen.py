#examen
peliculas = {
 'S001': ['Stranger Things', 'Netflix', 'Ciencia Ficcion', 'TEEN', True],
 'S002': ['The Mandalorian', 'Disney+', 'Sci-Fi', 'TEEN', False],
 'S003': ['The Boys', 'Prime Video', 'Accion', '18+', False]
}
metricas = {
 'S001': [0, 450],
 'S002': [2500, 120],
 'S003': [0, 890]
}

def displaymenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Total de reproducciones por plataforma")
    print("2. Búsqueda de series por rango de vistas")
    print("3. Actualizar precio de arriendo")
    print("4. Agregar nueva serie")
    print("5. Eliminar serie")
    print("6. Salir")
    print("=====================================")
    
def validar_menu(min,max):
    while True:
        try:
            user_input=int(input("Elija una opcion ingresando el numero correspondiente: "))
        except: print(f"Ingrese un numero entre {min} y {max}")
        else:
            if min<=user_input<=max:
                return user_input
            else: print(f"Ingrese un numero entre {min} y {max}")

def reproducciones_mostrar(plataforma_local):
    for codigo in peliculas:
        if peliculas[codigo][1].lower()==plataforma_local.lower():
            print(f"Reproducciones de {peliculas[codigo][1]}: {metricas[codigo][1]}")
            return
    print(f"No se encontro la plataforma {plataforma_local}")
            
def busqueda_rango(min_vistas,max_vistas):
    resultados=[]
    for codigo in metricas:
        if min_vistas<=metricas[codigo][1]<=max_vistas:
            resultados.append(
                f"{peliculas[codigo][0]}--{codigo}"
            )
    if resultados:
        resultados.sort()
        print(f"Peliculas encontradas entre {min_vistas} y {max_vistas}:")
        for item in resultados:
            print(item)
    else: print("No hay series en ese rango de reproducciones.")

def actualizar_precio(codigo,precio_nuevo):
    for codigo_en_lista in metricas:
        if codigo_en_lista.lower()==codigo.lower():
            metricas[codigo_en_lista][0]=precio_nuevo
            return True 
    return False
        
def validar_codigo(codigo):
    if codigo.split():
        if codigo not in peliculas:
            return True
        else:
            return False
    else:
        return False

def validar_titulo(titulo):
    if titulo.split():
        return True
    else:
        print("Titulo no debe estar vacio")
        return False

def validar_plataforma(plataforma):
    if plataforma.split():
        return True
    else:
        print("Plataforma no debe estar vacio")
        return False

def validar_genero(genero):
    if genero.split():
        return True
    else:
        print("Genero no debe estar vacio")
        return False

def validar_clas(clas):
    if clas=="TEEN" or clas=="+18":
        return True
    else:

        return False

def validar_og(og):
    if og.lower()==("s"):
        return True
    elif og.lower()==("n"):
        return False
    else:
        print("Debe ingresar 's' para si, o 'n' para no.")
        return -1

def validar_precio(precio):
    try:
        precio=int(precio)
    except:
        return False
    else:
        if precio>=0:
            return True
        else:
            
            return False
        
def validar_rep(rep):
    try:
        rep=int(rep)
    except:
        return False
    else:
        if rep>=0:
            return True
        else:
            return False
        
def ingresar(codigo,titulo,plataforma,genero,clasificacion,original,precio,reproducciones,local_peliculas,local_metricas):
    local_peliculas[codigo]=(
        [titulo, plataforma, genero, clasificacion,original]
        )
    local_metricas[codigo]=(
        [int(precio), int(reproducciones)]
    )
    return local_peliculas,local_metricas
    

def eliminar(codigo):
    existe_peliculas=False
    existe_metricas=False
    for item in peliculas:
        if item.lower()==codigo.lower():
            existe_peliculas=True 
            nombre_enlistado_peliculas=item
    for item in metricas:
        if item.lower()==codigo.lower():
            existe_metricas=True 
            nombre_enlistado_metricas=item
    if existe_peliculas and existe_metricas:
        #uso la version del str que calza 1:1 en cuanto a mayusculas, extraido directamente del dict
        print(f"Serie {peliculas[nombre_enlistado_peliculas][0]} eliminada")
        peliculas.pop(nombre_enlistado_peliculas)
        metricas.pop(nombre_enlistado_metricas)
        return True
    else:
        print("Codigo no existe")
        return False
                
        
    

while True:
    displaymenu()
    user_input=validar_menu(1,6)
    match user_input:
        case 1:
            plataforma=input("Ingrese la plataforma de la cual quiere visualizar reproducciones: ")
            reproducciones_mostrar(plataforma)
        case 2:
            while True:
                try:
                    min_vistas=int(input("Ingrese el minimo de vistas deseado: "))
                    max_vistas=int(input("Ingrese el maximo de visitas deseado: "))
                except: print("Debe ingresar valores enteros")
                else:
                    if min_vistas>=0 and max_vistas>=0:
                        break
            busqueda_rango(min_vistas,max_vistas)
        case 3:
            while True:
                target_codigo=input("Ingrese el codigo de la serie a actualizar: ")
                try:
                    nuevo_precio=int(input("Ingrese el nuevo valor a asignar: "))
                except: 
                    print("Debe ingresar un numero mayor o igual a 0")
                    break
                if nuevo_precio<0:
                    print("Debe ingresar un numero mayor o igual a 0")
                    break
                encontrado=actualizar_precio(target_codigo,nuevo_precio)
                if encontrado:
                    print("Precio actualizado")
                else: print("El código no existe")
                while True:
                    redo=input("¿Desea actualizar otro precio? s/n: ")
                    if redo!="n" and redo!="s":
                        print("Debe ingresar 's' o 'n'")
                    else: break
                if redo=="n":
                    break
            
        case 4:

            codigo=input("Ingrese el codigo: ")
            titulo=input("Ingrese el titulo: ")
            plataforma=input("Ingrese la plataforma: ")
            genero=input("Ingrese el genero: ")
            clasificacion=input("Ingrese la clasificacion ('TEEN' o '+18'): ")
            original=input("¿Es un titulo original? ingrese s/n: ")
            precio=input("Ingrese precio: ")
            reproducciones=input("Ingrese cantidad de reproducciones (en miles): ")
            validado=True
            if not validar_codigo(codigo):
                validado=False
                if not codigo.split():
                    print("ERROR: Ningun campo puede quedar vacio.")   
                else: print("Codigo ya existe")
            if not validar_titulo(titulo):
                validado=False
                print("ERROR: Ningun campo puede quedar vacio.") 
            if not validar_plataforma(plataforma):
                validado=False
                print("ERROR: Ningun campo puede quedar vacio.") 
            if not validar_genero(genero):
                validado=False
                print("ERROR: Ningun campo puede quedar vacio.") 
            if not validar_clas(clasificacion):
                validado=False
                print("ERROR: Clasificación debe ser 'TEEN' or '+18'")
            if validar_og(original)==-1:
                validado=False
                print("ERROR: Debe ingresar s/n para determinar si es un titulo original")
            if not validar_precio(precio):
                validado=False
                print("ERROR: Debe ingresar un precio como numero entero mayor o igual a 0")
            if not validar_rep(reproducciones):
                validado=False
                print("ERROR: Debe ingresar cantidad de reproducciones como numero entero mayor o igual a 0")
            if validado:
                peliculas,metricas=ingresar(codigo,titulo,plataforma,genero,clasificacion,original,precio,reproducciones,peliculas,metricas)
                print(f" Serie {titulo} ({codigo}) ingresada con exito")
            else:
                print("ERROR: No se ha ingresado la serie con exito")
        case 5:
            target=input("Ingrese el codigo de la serie a eliminar: ")
            eliminar(target)
        case 6:
            break
                
                    
                
        