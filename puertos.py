import socket
conexion= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
conexion.settimeout(0.5)
direccion_ip = "127.0.0.1"
direccion_valida = ["127.0.0.1", "localhost"]



while True:                                                       # ciclo while que se repite hasta que se ingrese el dato correcto
                                                             
    ip =input("Ingrese la ip: ")     
    if ip == "":
        ip = direccion_ip
        print(direccion_ip) 
        break 
    elif ip == "127.0.0.1" or ip == "localhost" : 
            print("La ip ingresda es :", ip)  
            break
    else:
        print("Aviso: solo se permite escanear 127.0.0.1 o localhost. Intente de nuevo.")          # conversion explicita a entero

                
# while True:       
#     while True:                                                       
#         try:                                                                  
#             p_inicial = int(input("Ingrese puerto inicial: "))
    
#             if p_inicial < 1 or p_inicial > 65635  : 
#                 print("Puerto fuera del rango, Ingrese nuvamente")  
#             else:
#                 print("Puerto valido", p_inicial)         
#                 break                                                    
#         except ValueError:                                           
#             print("El puerto debe ser un valor numerico")   
        
#     while True:                                                       
#         try:                                                                  
#             p_final = int(input("Ingrese puerto final: "))
    
#             if p_final < 1 or p_final > 65635  : 
#                 print("Puerto fuera del rango, Ingrese nuvamente")  
#             # elif p_final < p_inicial  : 
#             #             print("El puerto final no puede ser mayor al incial") 
#             else:
#                 print("Puerto valido", p_final)         
#                 break                                                    
#         except ValueError:                                           
#             print("El puerto debe ser un valor numerico")   

#     if p_inicial > p_final:
#         print("El puerto inicial no puede ser mayor que el final.")
#         print("Ingrese nuevamente los puertos.")
#     else:
#         break

# print("Rango válido.")
# print("Puerto inicial:", p_inicial)
# print("Puerto final:", p_final)


while True:

    # Validar puerto inicial
    while True:
        try:
            p_inicial = int(input("Ingrese puerto inicial: "))

            if p_inicial not in range(1, 65536):
                print("Puerto fuera del rango. Intente nuevamente.")
            else:
                break

        except ValueError:
            print("El puerto debe ser un valor numérico.")

    # Validar puerto final
    while True:
        try:
            p_final = int(input("Ingrese puerto final: "))

            if p_final not in range(1, 65536):
                print("Puerto fuera del rango. Intente nuevamente.")
            else:
                break

        except ValueError:
            print("El puerto debe ser un valor numérico.")

    # Validar el rango completo
    if p_inicial > p_final:
        print("El puerto inicial no puede ser mayor que el final.")
        print("Ingrese nuevamente los puertos.")
    else:
        break

print("Rango válido.")
print("Puerto inicial:", p_inicial)
print("Puerto final:", p_final)

# for puerto in range(p_inicial, p_final + 1):

#     conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     conexion.settimeout(0.5)

#     codigo_respuesta = conexion.connect_ex((ip, puerto))

#     print(f"Probando puerto {puerto}: resultado {codigo_respuesta}")

#     if codigo_respuesta == 0:
#         print(f"Puerto {puerto} ABIERTO")

#     conexion.close()

puertos_abiertos = []
puertos_revisados = 0

for puerto in range(p_inicial, p_final + 1):
    puertos_revisados += 1
    conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conexion.settimeout(0.5)

    codigo_respuesta = conexion.connect_ex((ip, puerto))

    if codigo_respuesta == 0:
        puertos_abiertos.append(puerto)
        match puerto:
            case 22:
                servicio = "SSH"
            case 80 | 8080:
                servicio = "HTTP"
            case 443:
                servicio = "HTTPS"
            case 3389:
                servicio = "RDP"
            case 21 | 23:
                servicio = "INSEGURO"
            case _:
                servicio = "desconocido"

        print(f"Puerto : {puerto} Abierto | Servicio: {servicio}")

    conexion.close()

print("\n----- RESUMEN DEL ESCANEO -----")
print("Puertos revisados:", puertos_revisados)
print("Cantidad de puertos abiertos:", len(puertos_abiertos))
print("Puertos abiertos:", puertos_abiertos)

for puerto in puertos_abiertos:
    if puerto == 21 or puerto == 23:
        print("ALERTA: Puerto inseguro abierto:", puerto)
        break
else:
    print("Sin puertos inseguros abiertos")