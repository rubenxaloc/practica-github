#Todos están en MB

codigo = input("Introduce un código: ")
codigo=codigo.strip() #1. Eliminar los posibles espacios al principio y al final del código. 

mayusculas = codigo.upper() #2. Mostrar el código completamente en mayúsculas. 
minusuculas = codigo.lower() #3. Mostrar el código completamente en minúsculas. 
longitud = len(codigo) # 4. Mostrar cuántos caracteres tiene el código, sin contar los espacios exteriores. 
guion = codigo.count("-") #5. Comprobar cuántas veces aparece el carácter ‘-‘ en el código.
codigo = codigo.replace("-", "*")
#codigo = codigo.replace("-", "*")
if "TEC" in codigo.upper() #6. Comprobar si el código contiene la palabra TEC (sin distinguir entre mayúsculas y minúsculas). 
    contiene = "SI"     #Buscar hacerlo de otra forma
else:
    contiene = "NO"
if codigo[-2:]=="25":
    coleccion = "SI"
else:
    coleccion = "NO"

print("May:", mayusculas, "/Min", minusuculas, "/Caracteres", longitud, "/Veces que aparece -", guion, "/El código tiene la palabra TEC o tec", codigo, falta el print del apartado 7 de los ejercicios)
#Falta un print, comprobar si es correcto