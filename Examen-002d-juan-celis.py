#diccionarios
recorridos = {
'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'día', True],
'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'día', False],
'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'día', True],
'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
'R006': ['Santiago', 'Rancagua', 90, 'normal', 'día', True]
}
venta = {
'R001': [7990, 20],
'R002': [25990, 0],
'R003': [1990, 35],
'R004': [12990, 8],
'R005': [18990, 3],
'R006': [4990, 12]
}
#funciones
def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Asientos por ciudad de origen
2. Búsqueda de recorridos por rango de precio
3. Actualizar precio de recorrido
4. Agregar recorrido
5. Eliminar recorrido
6. Salir
=====================================""")
    
def leer_opcion():
    while True:
        try:
            opcion=int(input("ingrese una opcion: "))
            if opcion>=0 and opcion<=6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def asientos_origen(origen,recorridos,venta):
    total=0
    for i in recorridos:
        if recorridos[i][0].upper()==origen:
            total=total+venta[i][1]
    print(f"El total de asientos disponibles es: {total}")

def busqueda_precio(p_min,p_max,recorridos,venta):
    lista=[]
    listota=[]
    for i in venta:
        if venta[i][0]>=p_min and venta[i][0]<=p_max and venta[i][1]!=0:
            lista.append(i)
    for i in lista:
        if i in recorridos:
            listota.append(f"{recorridos[i][0]}--{recorridos[i][1]}--{i}")
    listota.sort()
    if listota==[]:
        print("No hay recorridos en ese rango de precios.")
    else:
        print(f"Los recorridos encontrados son: {listota}")
def buscar_codigo(codigo,recorridos,venta):
    if codigo in recorridos and codigo in venta:
        return True
    else:
        return False
def actualizar_precio(codigo,nuevo_precio,recorridos,venta):
    if buscar_codigo(codigo,recorridos,venta)==True:
        venta[codigo][0]=nuevo_precio
        return True
    else:
        return False

def eliminar_recorrido(codigo,recorridos,venta):
   if buscar_codigo(codigo,recorridos,venta)==True:
       recorridos.pop(codigo)
       venta.pop(codigo)
       return True
   else:
       return False
def validar_codigo(codigo,recorridos,venta):
    if codigo in recorridos and codigo in venta or codigo=="":
        return False
    else:
        return True

def validar_origen(origen):
    if origen!="":
        return True
    else:
        return False

def validar_destino(desitno):
    if desitno!="":
        return True
    else:
        return False
    
def validar_distancia(distancia):
    if distancia>0:
        return True
    else:
        return False

def validar_tipo_de_bus(tipo_de_bus):
    if tipo_de_bus=="normal" or tipo_de_bus=="semi-cama" or tipo_de_bus=="cama":
        return True
    else:
        return False
def validar_servicio(servicio):
    if servicio=="dia" or servicio=="noche" or servicio=="día":
        return True
    else:
        return False
    
def validar_tiene_wifi(wifi):
    if wifi=="s":
        return True
    elif wifi=="n":
        return False
    else:
        return None
    
def validar_precio(precio):
    if precio>0:
        return True
    else:
        return False
    
def validar_asientos(asientos):
    if asientos>0:
        return True
    else:
        return False

def agregar_recorrido(codigo,origen,destino,distancia,tipo_de_bus,servicio,wifi,precio,asientos,recorridos,venta):
    if buscar_codigo(codigo,recorridos,venta)==False:
        recorridos[codigo]=[origen,destino,distancia,tipo_de_bus,servicio,wifi]
        venta[codigo]=[precio,asientos]
        return True
    else:
        return False

#menu
while True:
    mostrar_menu()
    opcion=leer_opcion()
    if opcion==1:
        origen=input("Ingrese ciudad de origen a consultar: ").upper()
        asientos_origen(origen,recorridos,venta)
    elif opcion==2:
        while True:
            try:
                p_min=int(input("ingrese el precio minimo del rango: "))
                p_max=int(input("ingrese un precio maximo del rango: "))
                if p_min>=0 and p_max>=p_min:
                    break
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_min,p_max,recorridos,venta)
    elif opcion==3:
        while True:
            codigo=input("Ingrese código del recorrido: ").upper()
            while True:
                try:
                    nuevo_precio=int(input("Ingrese nuevo precio: "))
                    if nuevo_precio>0:
                        break
                    else:
                        raise ValueError
                except ValueError:
                    print("ingrese un numero positivo mayor a 0")
            if actualizar_precio(codigo,nuevo_precio,recorridos,venta)==True:
                print("Precio actualizado")
            else:
                print("El código no existe")
            continuar=input("¿Desea actualizar otro precio (s/n)?: ").lower()
            if continuar=="n":
                break
    elif opcion==4:
        codigo=input("Ingrese código del recorrido: ").strip()
        origen=input("Ingrese origen: ").strip()
        destino=input("Ingrese destino: ").strip()
        distancia=int(input("Ingrese distancia (km): "))
        tipo_de_bus=input("Ingrese tipo de bus (normal/semi-cama/cama): ").lower()
        servicio=input("Ingrese servicio (dia/noche): ").lower()
        wifi=input("¿Tiene WiFi? (s/n): ").lower()
        precio=int(input("Ingrese precio: "))
        asientos=int(input("Ingrese asientos: "))
        if validar_codigo(codigo,recorridos,venta)==True and validar_origen(origen)==True and validar_destino(destino)==True and validar_distancia(distancia)==True and validar_tipo_de_bus(tipo_de_bus)==True and validar_servicio(servicio)==True and validar_tiene_wifi(wifi)==True or validar_tiene_wifi(wifi)==False and validar_precio(precio)==True and validar_asientos(asientos)==True:
            agregar_recorrido(codigo,origen,destino,distancia,tipo_de_bus,servicio,wifi,precio,asientos,recorridos,venta)
            print("Recorrido agregado")
        else:
            print("El código ya existe")   
    elif opcion==5:
        codigo=input("Ingrese código del recorrido: ").upper()
        if eliminar_recorrido(codigo,recorridos,venta)==True:
            print("Recorrido eliminado")
        else:
            print("El código no existe")
    elif opcion==6:
        print("Programa finalizado.")
        break