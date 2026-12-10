print("INSTRUCCIONES")
print("1. La longitud del password tiene que tener entre 6 y 8 caracteres")
print("2. Forzar los siguientes valores según la posición indicada:")
print("  Posición 1 Un número mayor o igual 1 y menor o igual que 5")
print("  Posición 2 Una letra minúscula")
print("  Posición 3 Una letra mayúscula")
print("  Posición 4 Uno de los siguientes símbolos *, _, @")
print("  Posición 5 Una letra minúscula")
print("  Posición 6 Un número mayor o igual 6 y menor o igual que 9")
print("  Posición 7 Uno de los siguientes símbolos &,/, #")
print("  Posición 8 Un número menor o igual que 5")

password = input("Introduce la palabra clave: ")
longitud = len(password)
errores = 0

if longitud < 6 or longitud > 8:
    print("Error, el password tiene una longitud de " + str(longitud) + " caracteres y no cumple los requisitos")
                                                    #La función de str(longitud) me la proporcionó la IA
    errores = errores + 1
else:
    if password[0] not in "12345":
        print("Error en el carácter 1", end=" ") #Mis compañeros de clase me explicaron end=" " para concatenar los errores
        errores = errores + 1

    if password[1] not in "abcdefghijklmnñopqrstuvwxyz":
        print("Error en el carácter 2", end=" ")
        errores = errores + 1

    if password[2] not in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ":
        print("Error en el carácter 3", end=" ")
        errores = errores + 1

    if password[3] not in "*_@":
        print("Error en el carácter 4", end=" ")
        errores = errores + 1

    if password[4] not in "abcdefghijklmnñopqrstuvwxyz":
        print("Error en el carácter 5", end=" ")
        errores = errores + 1

    if password[5] not in "6789":
        print("Error en el carácter 6", end=" ")
        errores = errores + 1

    if longitud >= 7 and password[6] not in "&/#":
        print("Error en el carácter 7", end=" ")
        errores = errores + 1

    if longitud == 8 and password[7] not in "012345":
        print("Error en el carácter 8", end=" ")
        errores = errores + 1

if errores == 0:
    print("El formato del PASSWORD es correcto")

    