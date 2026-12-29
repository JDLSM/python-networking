i=1
valido = True
ip_address = []

while (i<=4 and valido == True):
    valor_octeto = input(f"Ingrese el octeto numero {i}:")
    if int(valor_octeto) < 0 or int(valor_octeto) > 255:
        print(f"El octeto {int(valor_octeto)} no es valido (su valor debe estar entre 0 y 255)")
        valido = False
    else:
        ip_address.append(valor_octeto)
        i = i+1

if valido == False:
    print("Direccion IP ingresada es incorrecta")
else:
    resultado = ".".join(ip_address)
    print(f"{resultado}")
