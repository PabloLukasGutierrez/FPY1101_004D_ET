recorridos={
    'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'día', True],
    'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
    'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'día', False],
    'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'día', True],
    'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
    'R006': ['Santiago', 'Rancagua', 90, 'normal', 'día', True]
}
venta={
    'R001': [7990, 20],
    'R002': [25990, 0],
    'R003': [1990, 35],
    'R004': [12990, 8],
    'R005': [18990, 3],
    'R006': [4990, 12]
}
def mostrar_menu():
    print("""
========== MENÚ PRINCIPAL ==========
1. Asientos por ciudad de origen
2. Búsqueda de recorridos por rango de precio
3. Actualizar precio de recorrido
4. Agregar recorrido
5. Eliminar recorrido
6. Salir
=====================================""")
def leer_opcion():
    while(True):
        try:
            valor=int(input("Ingrese su opción: "))
            if valor<1 or valor>6:
                print("Opción inválida. Esta tiene que ser 1,2,3,4,5 o 6.")
            else:
                return valor
        except Exception:
            print("Por favor, ingresar solo números.")
def diccionario_vacio(pDiccionario):
    if pDiccionario=={}:
        return True
def asientos_origen(pOrigen:str,pDiccionario:dict,pDiccionarioDos:dict):
    contador=0
    for i in pDiccionario.keys():
        if pDiccionario[i][0].lower()==pOrigen.lower():
            contador+=pDiccionarioDos[i][1]
    print(f"La cantidad de asientos disponibles en {pOrigen.title()} es: {contador}")
def busqueda_precio(p_min:int,p_max:int,pDict:dict,pDictDos:dict):
    lista_en_rango=[]
    for i in pDictDos.keys():
        if pDictDos[i][0]>=p_min and pDictDos[i][0]<=p_max and pDictDos[i][1]!=0:
            lista_en_rango.append(f"Origen: {pDict[i][0]}, Destino: {pDict[i][1]}, Código: {i}")
    if lista_en_rango==[]:
        print("No hay recorridos en ese rango de precio.")
    else:
        lista_en_rango.sort()
        for i in lista_en_rango:
            print(i)
def buscar_codigo(pCodigo,parametroDict:dict):
    for i in parametroDict.keys():
        if i==pCodigo:
            return True
def actualizar_precio(pCodigo:str,nuevo_precio:int,parametroDict:dict):
    if buscar_codigo(pCodigo,parametroDict)==True:
        parametroDict[pCodigo][0]=nuevo_precio
        return True
    else:
        return False
def validar_sin_espacios_blanco(pStr:str):
    if pStr.strip()=="":
        return False
    else:
        return True
def validar_entero_mayor_cero(pInt:int):
    if pInt<=0:
        return False
    else:
        return True
def validar_tipo_bus(pStr:str):
    if pStr.lower()!="normal" and pStr.lower()!="semi-cama" and pStr.lower()!="cama":
        return False
    else:
        return True
def validar_dia_noche(pStr:str):
    if pStr.lower()!="dia" and pStr.lower()!="noche":
        return False
    else:
        return True
def validar_s_n(pStr:str):
    if pStr.lower()!="s" and pStr.lower()!="n":
        return False
    else:
        return True
def validar_entero_mayor_igual_cero(pInt:int):
    if pInt<0:
        return False
    else:
        return True
def agregar_recorrido(pCodigo:str,pOrigen,pDestino,pDistancia,pTipo,pServicio,pWifi,pPrecio,pAsientos,pDict:dict,pDictDos:dict):
    if buscar_codigo(pCodigo,pDict)==True:
        return False
    else:
        pDict.update({pCodigo.upper():[pOrigen,pDestino,pDistancia,pTipo,pServicio,pWifi]})
        pDictDos.update({pCodigo.upper():[pPrecio,pAsientos]})
        return True
def eliminar_recorrido(pCodigo:str,pDict:dict,pDictDos:dict):
    if buscar_codigo(pCodigo,pDict)==True:
        del pDict[pCodigo]
        del pDictDos[pCodigo]
        return True
    else:
        return False

while(True):
    contador_errores=0
    mostrar_menu()
    opcion=leer_opcion()
    if opcion==1:
        if diccionario_vacio(recorridos)==True:
            print("El diccionario está vacío!")
            continue
        origenBuscar=input("Ingrese el punto de origen del recorrido para obtener sus asientos disponibles: ")
        asientos_origen(origenBuscar,recorridos,venta)
    if opcion==2:
        if diccionario_vacio(recorridos)==True:
            print("El diccionario está vacío!")
            continue
        while(True):
            try:
                precioMinimo=int(input("Ingrese el precio minimo: "))
                precioMaximo=int(input("Ingrese el precio máximo: "))
                if precioMinimo<0 or precioMaximo<0:
                    print("Los valores tienen que ser mayores o iguales a cero!")
                elif precioMinimo>precioMaximo:
                    print("El precio minimo no puede ser mayor al máximo")
                else:
                    break
            except Exception:
                print("Por favor ingresar solo números enteros...")
        busqueda_precio(precioMinimo,precioMaximo,recorridos,venta)
    if opcion==3:
        if diccionario_vacio(recorridos)==True:
            print("El diccionario está vacío!")
            continue
        while(True):
            codigoBuscar=input("Ingrese el código a buscar: ").upper()
            while(True):
                try:
                    nuevoPrecio=int(input("Ingrese el nuevo precio: "))
                    if nuevoPrecio<=0:
                        print("El número tiene que ser un entero positivo!")
                    else:
                        break
                except Exception:
                    print("Solo se admiten números enteros...")
            if actualizar_precio(codigoBuscar,nuevoPrecio,venta)==True:
                print("Se ha actualizado el precio.")
            else:
                print("No se ha encontrado el código.")
            while(True):
                opcionSiNo=input("¿Desea actualizar otro precio (s/n)")
                if opcionSiNo.lower()!="s" and opcionSiNo.lower()!="n":
                    print("Solo se admiten las opcions 's' y 'n'.")
                else:
                    break
            if opcionSiNo.lower()=="s":
                continue
            else:
                break
    if opcion==4:
        codigo=input("Ingrese el código del recorrido: ").upper()
        origen=input("Ingrese el origen del recorrido: ")
        destino=input("Ingrese el destino del recorrido: ")
        try:
            distancia_km=int(input("Ingrese la distancia en Kms del recorrido: "))#si no usa el try/except acá, entonces el programa se puede buguear.
        except Exception:
            print("Valor incorrecto, solo se permiten enteros!")
            continue
        tipo_bus=input("Ingrese el tipo de bus(normal, semi-cama, cama): ")
        servicio=input("Ingrese el horario de servicio del recorrido(dia o noche): ")
        tiene_wifi=input("Tiene wi-fi el bus? (s/n):")
        try:
            precio=int(input("Ingrese el precio del pasaje: "))
        except:
            print("Valor incorrecto, solo se permiten números enteros!")
        try:
            asientos=int(input("Ingrese el número de asientos: "))
        except Exception:
            print("Valor incorrecto, solo se permiten enteros!")
        if validar_sin_espacios_blanco(codigo)==False:
            print("El código no puede tener espacios en blanco o estar vacio.")
            contador_errores+=1
        if validar_sin_espacios_blanco(origen)==False:
            print("El origen no puede contener espacios en blanco o estar vacio.")
            contador_errores+=1
        if validar_sin_espacios_blanco(destino)==False:
            print("El destino no puede contener espacios en blanco o estar vacio.")
            contador_errores+=1
        if validar_entero_mayor_cero(distancia_km)==False:
            print("La distancia tiene que ser mayor que cero.")
            contador_errores+=1
        if validar_tipo_bus(tipo_bus)==False:
            print("Solo se admiten los tipo de buses 'normal', 'semi-cama', 'cama'")
            contador_errores+=1
        if validar_dia_noche(servicio)==False:
            print("Solo se admite 'dia' o 'noche'.")
            contador_errores+=1
        if validar_s_n(tiene_wifi)==False:
            print("Solo se admite 's' o 'n'.")
            contador_errores+=1
        elif tiene_wifi.lower()=="s":
            tiene_wifi=True
        else:
            tiene_wifi=False
        if validar_entero_mayor_cero(precio)==False:
            print("El precio tiene que ser entero y mayor que cero.")
            contador_errores+=1
        if validar_entero_mayor_igual_cero(asientos)==False:
            print("El número de asientos no puede ser negativo! ")
            contador_errores+=1
        if contador_errores!=0:
            continue
        if agregar_recorrido(codigo,origen,destino,distancia_km,tipo_bus,servicio,tiene_wifi,precio,asientos,recorridos,venta)==True:
            print("Se ha agregado el recorrido!")
        else:
            print("Ese código ya se encuentra!")
    if opcion==5:
        if diccionario_vacio(recorridos)==True:
            print("El diccionario está vacío!")
            continue
        codigoBuscar=input("Ingrese el código a buscar: ").upper()
        if eliminar_recorrido(codigoBuscar,recorridos,venta)==True:
            print("Se ha eliminado correctamente!")
        else:
            print("No se ha encontrado el código...")
    if opcion==6:
        print("Programa finalizado.")
        break

        


            