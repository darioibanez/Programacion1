import socket
direccion_ip = "127.0.0.1"
#direccion_valida = ["127.0.0.1", "localhost"]

# ciclo while principal que se repite hasta que se ejecute todo el código
# al terminar un escaneo pregunta al usurio si desea hacer otro
while True: 

    #ciclo while que se repite hasta que se valide la IP 127.0.0.1 o loclahost
    while True:
        ip =input("Ingrese la ip: ")                                                       
        if ip == "":
            ip = direccion_ip
            print(direccion_ip) 
            break 
        # elif ip in direccion_valida:                # comprueba si está en la lista
        #     print("La ip ingresada es:", ip)
        #     break
        elif ip == "127.0.0.1" or ip == "localhost" : 
                print("La ip ingresda es :", ip)  
                break
        else:
            print("Aviso: solo se permite escanear 127.0.0.1 o localhost. Intente de nuevo.")          

    #ciclo while que se repite hasta que se valide los puertos
    while True:
        #ciclo while que se repite hasta que se valide el puerto incial
        while True:
            try:
                p_inicial = int(input("Ingrese puerto inicial: "))
                if p_inicial not in range(1, 65536):
                    print("Puerto fuera del rango. Intente nuevamente.")
                else:
                    break
            except ValueError:
                print("El puerto debe ser un valor numérico.")

        #ciclo while que se repite hasta que se valide el puerto final
        while True:
            try:
                p_final = int(input("Ingrese puerto final: "))
                if p_final not in range(1, 65536):
                    print("Puerto fuera del rango. Intente nuevamente.")
                else:
                    break
            except ValueError:
                print("El puerto debe ser un valor numérico.")

        #condiconal del ciclo WHILE de validacion de puertos 
        if p_inicial > p_final:
            print("El puerto inicial no puede ser mayor que el final.")
            print("Ingrese nuevamente los puertos.")
        else:
            break

    puertos_abiertos = []
    puertos_revisados = 0

    #Escaneo de Puertos 
    for puerto in range(p_inicial, p_final + 1):               
        puertos_revisados += 1
        conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        conexion.settimeout(0.5)
        codigo_respuesta = conexion.connect_ex((ip, puerto))

        
        #Identificdor de servicio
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

    #cico para validar un puerto inseguro
    for puerto in puertos_abiertos:
        if puerto == 21 or puerto == 23:
            print("ALERTA: Puerto inseguro abierto:", puerto)
            break
    else:
        print("Sin puertos inseguros abiertos")

    respuesta = input("¿Escanear de nuevo? (s/n): ").lower().strip()
    if respuesta in ["s", "si", "sí"]:
        print("\nIniciando nuevo escaneo...\n")
    else:
        print("Gracias por utilizar el escáner. ¡Hasta pronto!")
        break
